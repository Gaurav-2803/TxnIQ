import { HttpInterceptorFn, HttpResponse } from '@angular/common/http';
import { delay, of, throwError } from 'rxjs';

import { AuthResponse } from '../../features/auth/data-access/auth.models';

const createResponse = (message: string): AuthResponse => ({
  token: 'txniq-demo-token',
  message,
});

/**
 * Development-only in-memory API. It keeps the UI fully functional until a real
 * backend is connected, while still exercising HttpClient and the token interceptor.
 */
export const mockApiInterceptor: HttpInterceptorFn = (request, next) => {
  if (request.method !== 'POST' || !request.url.startsWith('/api/auth/')) {
    return next(request);
  }

  if (request.url === '/api/auth/login') {
    return of(new HttpResponse({ body: createResponse('Welcome back — your dashboard is ready.') })).pipe(delay(450));
  }

  if (request.url === '/api/auth/google') {
    return of(new HttpResponse({ body: createResponse('Google sign-in will connect here once authentication is configured.') })).pipe(delay(650));
  }

  return throwError(() => new Error('The requested mock authentication endpoint does not exist.'));
};
