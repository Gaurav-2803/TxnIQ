import { HttpInterceptorFn } from '@angular/common/http';

const DEMO_TOKEN = 'txniq-demo-token';

/** Adds the current demo token to every API request. Replace the token source with real auth later. */
export const tokenInterceptor: HttpInterceptorFn = (request, next) => {
  const token = sessionStorage.getItem('txniq_access_token') ?? DEMO_TOKEN;

  return next(
    request.clone({
      setHeaders: { Authorization: `Bearer ${token}` },
    }),
  );
};
