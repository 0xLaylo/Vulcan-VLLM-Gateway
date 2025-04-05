/**
 * Client configuration
 */

export interface ClientConfig {
  baseUrl: string;
  apiKey?: string;
  timeout?: number;
  retries?: number;
}

export const defaultConfig: ClientConfig = {
  baseUrl: 'http://localhost:8000',
  timeout: 30000,
  retries: 3,
};

