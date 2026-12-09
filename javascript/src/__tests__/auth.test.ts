import type { AxiosResponse, InternalAxiosRequestConfig } from 'axios';

import { OAuth2ClientCredentials } from '../auth';
import type { Client } from '../auth';

const OPTS = {
  lmsUrl: 'https://lms.example.com/',
  clientId: 'id',
  clientSecret: 'secret',
  studioUrl: 'https://studio.example.com/',
};

function mockTokenResponse(token = 'tok-1', expiresIn = 3600) {
  return {
    ok: true,
    status: 200,
    json: async () => ({ access_token: token, expires_in: expiresIn }),
  } as Response;
}

/** Send one request through `client` without the network and return its Authorization header. */
async function authorizationSent(client: Client): Promise<string | undefined> {
  let sent: string | undefined;
  client.instance.defaults.adapter = async (config: InternalAxiosRequestConfig): Promise<AxiosResponse> => {
    sent = config.headers.get('Authorization') as string | undefined;
    return { data: {}, status: 200, statusText: 'OK', headers: {}, config };
  };
  await client.get({ url: '/api/example/' });
  return sent;
}

describe('OAuth2ClientCredentials', () => {
  afterEach(() => {
    jest.restoreAllMocks();
  });

  it('requests a token with the client_credentials grant', async () => {
    const fetchMock = jest.fn().mockResolvedValue(mockTokenResponse());
    global.fetch = fetchMock as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    expect(await auth.getToken()).toBe('tok-1');

    const [url, init] = fetchMock.mock.calls[0];
    expect(url).toBe('https://lms.example.com/oauth2/access_token');
    expect(init.method).toBe('POST');
    const body = init.body.toString();
    expect(body).toContain('grant_type=client_credentials');
    expect(body).toContain('token_type=jwt');
  });

  it('caches the token across calls', async () => {
    const fetchMock = jest.fn().mockResolvedValue(mockTokenResponse());
    global.fetch = fetchMock as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    await auth.getToken();
    await auth.getToken();

    expect(fetchMock).toHaveBeenCalledTimes(1);
  });

  it('refetches once the token is inside the refresh buffer', async () => {
    const fetchMock = jest
      .fn()
      .mockResolvedValueOnce(mockTokenResponse('tok-1', 30))
      .mockResolvedValueOnce(mockTokenResponse('tok-2', 3600));
    global.fetch = fetchMock as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials({ ...OPTS, refreshBufferSeconds: 60 });
    expect(await auth.getToken()).toBe('tok-1');
    expect(await auth.getToken()).toBe('tok-2');
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  it('throws when the token endpoint fails', async () => {
    global.fetch = jest.fn().mockResolvedValue({ ok: false, status: 401 }) as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    await expect(auth.getToken()).rejects.toThrow('HTTP 401');
  });

  it('defaults the refresh buffer to ten minutes', async () => {
    const fetchMock = jest
      .fn()
      .mockResolvedValueOnce(mockTokenResponse('tok-1', 500))
      .mockResolvedValueOnce(mockTokenResponse('tok-2', 3600));
    global.fetch = fetchMock as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    expect(await auth.getToken()).toBe('tok-1');
    expect(await auth.getToken()).toBe('tok-2');
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  it('shares one token fetch between concurrent requests', async () => {
    let resolveFetch: (r: Response) => void = () => {};
    const fetchMock = jest.fn().mockReturnValue(
      new Promise<Response>((resolve) => {
        resolveFetch = resolve;
      }),
    );
    global.fetch = fetchMock as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    const tokens = Promise.all([auth.getToken(), auth.getToken(), auth.getToken()]);
    resolveFetch(mockTokenResponse());

    expect(await tokens).toEqual(['tok-1', 'tok-1', 'tok-1']);
    expect(fetchMock).toHaveBeenCalledTimes(1);
  });

  it('fetches again after a failed fetch', async () => {
    const fetchMock = jest
      .fn()
      .mockResolvedValueOnce({ ok: false, status: 503 })
      .mockResolvedValueOnce(mockTokenResponse());
    global.fetch = fetchMock as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    await expect(auth.getToken()).rejects.toThrow('HTTP 503');
    expect(await auth.getToken()).toBe('tok-1');
  });

  it('sends the JWT on each request rather than fixing it at client creation', async () => {
    global.fetch = jest.fn().mockResolvedValue(mockTokenResponse()) as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    const client = await auth.getStudioClient();

    expect(client.getConfig().headers).toMatchObject({ Accept: 'application/json' });
    expect(client.getConfig().headers).not.toHaveProperty('Authorization');
    expect(await authorizationSent(client)).toBe('JWT tok-1');
  });

  it('fetches a new token for a held client once the old one nears expiry', async () => {
    const fetchMock = jest
      .fn()
      .mockResolvedValueOnce(mockTokenResponse('tok-1', 3600))
      .mockResolvedValueOnce(mockTokenResponse('tok-2', 3600));
    global.fetch = fetchMock as unknown as typeof fetch;
    const start = Date.now();
    const now = jest.spyOn(Date, 'now').mockReturnValue(start);

    const auth = new OAuth2ClientCredentials(OPTS);
    const client = await auth.getStudioClient();
    expect(await authorizationSent(client)).toBe('JWT tok-1');
    expect(fetchMock).toHaveBeenCalledTimes(1);

    now.mockReturnValue(start + 3100 * 1000);
    expect(await authorizationSent(client)).toBe('JWT tok-2');
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  it('keeps caller headers on the client', async () => {
    global.fetch = jest.fn().mockResolvedValue(mockTokenResponse()) as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    const client = await auth.getStudioClient({ 'X-Trace': 'abc' });

    expect(client.getConfig().headers).toMatchObject({ 'X-Trace': 'abc' });
  });

  it('throws from getStudioClient when studioUrl is missing', async () => {
    global.fetch = jest.fn().mockResolvedValue(mockTokenResponse()) as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials({ ...OPTS, studioUrl: undefined });
    await expect(auth.getStudioClient()).rejects.toThrow('studioUrl must be set');
  });

  it('points the lms client at the lms service root', async () => {
    global.fetch = jest.fn().mockResolvedValue(mockTokenResponse()) as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    const client = await auth.getLmsClient();

    expect(client.getConfig().baseURL).toBe('https://lms.example.com');
  });

  it('points the studio client at the studio service root', async () => {
    global.fetch = jest.fn().mockResolvedValue(mockTokenResponse()) as unknown as typeof fetch;

    const auth = new OAuth2ClientCredentials(OPTS);
    const client = await auth.getStudioClient();

    expect(client.getConfig().baseURL).toBe('https://studio.example.com');
  });
});
