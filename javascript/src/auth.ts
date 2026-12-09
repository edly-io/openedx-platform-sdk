import type { InternalAxiosRequestConfig } from 'axios';

import { createClient } from './generated/client';

const TOKEN_ENDPOINT = '/oauth2/access_token';

export interface OAuth2Options {
  lmsUrl: string;
  clientId: string;
  clientSecret: string;
  studioUrl?: string;
  refreshBufferSeconds?: number;
}

export type Client = ReturnType<typeof createClient>;

/**
 * Fetches and caches a JWT from the LMS OAuth2 endpoint, fetching a new one
 * `refreshBufferSeconds` before expiry. Clients made here ask for the current
 * token on every request, so one can be held for longer than a token lives.
 * Open edX expects the "JWT" prefix, not "Bearer".
 */
export class OAuth2ClientCredentials {
  private readonly lmsUrl: string;

  private readonly clientId: string;

  private readonly clientSecret: string;

  private readonly studioUrl: string;

  private readonly refreshBufferSeconds: number;

  private token: string | null = null;

  private expiresAt = 0;

  private pending: Promise<void> | null = null;

  constructor(options: OAuth2Options) {
    this.lmsUrl = options.lmsUrl.replace(/\/+$/, '');
    this.clientId = options.clientId;
    this.clientSecret = options.clientSecret;
    this.studioUrl = (options.studioUrl ?? '').replace(/\/+$/, '');
    this.refreshBufferSeconds = options.refreshBufferSeconds ?? 600;
  }

  private async fetchToken(): Promise<void> {
    const body = new URLSearchParams({
      grant_type: 'client_credentials',
      client_id: this.clientId,
      client_secret: this.clientSecret,
      token_type: 'jwt',
    });

    const response = await fetch(`${this.lmsUrl}${TOKEN_ENDPOINT}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body,
    });

    if (!response.ok) {
      throw new Error(`Failed to obtain access token: HTTP ${response.status}`);
    }

    const data = (await response.json()) as { access_token: string; expires_in?: number };
    this.token = data.access_token;
    this.expiresAt = Date.now() / 1000 + (data.expires_in ?? 3600);
  }

  async getToken(): Promise<string> {
    if (this.token === null || Date.now() / 1000 >= this.expiresAt - this.refreshBufferSeconds) {
      // Requests that find the token stale at the same time share one fetch.
      this.pending ??= this.fetchToken().finally(() => {
        this.pending = null;
      });
      await this.pending;
    }
    return this.token as string;
  }

  /**
   * Returns a client for `baseUrl`. A request interceptor sets the
   * `Authorization` header from `getToken()` on each request, so the token is
   * looked up when a request is made, not when the client is created. The
   * first token is fetched here, so bad credentials fail early.
   */
  async getClient(baseUrl: string, headers: Record<string, string> = {}): Promise<Client> {
    await this.getToken();
    const client = createClient({
      baseURL: baseUrl.replace(/\/+$/, ''),
      headers: { Accept: 'application/json', ...headers },
    });
    client.instance.interceptors.request.use(async (config: InternalAxiosRequestConfig) => {
      config.headers.set('Authorization', `JWT ${await this.getToken()}`);
      return config;
    });
    return client;
  }

  /**
   * Returns a client for Studio's APIs. Generated paths are relative to the
   * service root (`/api/contentstore/...`, `/api/authoring/...`), so the base
   * URL is `studioUrl` itself and one client reaches every Studio namespace.
   */
  async getStudioClient(headers?: Record<string, string>): Promise<Client> {
    if (!this.studioUrl) {
      throw new Error('studioUrl must be set on OAuth2ClientCredentials to use getStudioClient()');
    }
    return this.getClient(this.studioUrl, headers);
  }

  /**
   * Returns a client for the LMS's APIs. Generated paths are relative to the
   * service root (`/api/enrollment/v2/...`), so the base URL is `lmsUrl`
   * itself and one client reaches every LMS namespace.
   */
  async getLmsClient(headers?: Record<string, string>): Promise<Client> {
    return this.getClient(this.lmsUrl, headers);
  }
}
