import { Injectable, inject } from "@angular/core";
import { Observable, tap } from "rxjs";

import { DummyHttpService } from "../../../core/http/dummy-http.service";
import { AuthResponse, LoginCredentials } from "./auth.models";

@Injectable({ providedIn: "root" })
export class AuthService {
  private readonly http = inject(DummyHttpService);

  signIn(credentials: LoginCredentials): Observable<AuthResponse> {
    return this.http
      .post<AuthResponse>("/api/auth/login", credentials)
      .pipe(tap((response) => this.saveToken(response.token)));
  }

  signInWithGoogle(): Observable<AuthResponse> {
    return this.http
      .post<AuthResponse>("/api/auth/google", {})
      .pipe(tap((response) => this.saveToken(response.token)));
  }

  private saveToken(token: string): void {
    sessionStorage.setItem("txniq_access_token", token);
  }
}
