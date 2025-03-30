/**
 * Error types
 */

export class VulcanError extends Error {
  constructor(message: string, public code?: string) {
    super(message);
    this.name = 'VulcanError';
  }
}

export class RateLimitError extends VulcanError {
  constructor(message: string = 'Rate limit exceeded') {
    super(message, 'RATE_LIMIT');
    this.name = 'RateLimitError';
  }
}

export class BackendError extends VulcanError {
  constructor(message: string = 'Backend error') {
    super(message, 'BACKEND_ERROR');
    this.name = 'BackendError';
  }
}

