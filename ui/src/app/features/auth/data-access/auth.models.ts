export interface LoginCredentials {
  email: string;
  password: string;
  keepSignedIn: boolean;
}

export interface AuthResponse {
  token: string;
  message: string;
}
