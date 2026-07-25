import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

/** Small HTTP seam for demo endpoints; swap its base URLs when the backend is ready. */
@Injectable({ providedIn: 'root' })
export class DummyHttpService {
  private readonly http = inject(HttpClient);

  post<TResponse>(url: string, body: unknown): Observable<TResponse> {
    return this.http.post<TResponse>(url, body);
  }
}
