import {
  ChangeDetectionStrategy,
  Component,
  inject,
  signal,
} from "@angular/core";
import { FormBuilder, ReactiveFormsModule, Validators } from "@angular/forms";
import { MatButtonModule } from "@angular/material/button";
import { MatCardModule } from "@angular/material/card";
import { MatCheckboxModule } from "@angular/material/checkbox";
import { MatDividerModule } from "@angular/material/divider";
import { MatFormFieldModule } from "@angular/material/form-field";
import { MatInputModule } from "@angular/material/input";
import { MatProgressSpinnerModule } from "@angular/material/progress-spinner";
import { MatSnackBar, MatSnackBarModule } from "@angular/material/snack-bar";
import { FontAwesomeModule } from "@fortawesome/angular-fontawesome";
import { faGoogle } from "@fortawesome/free-brands-svg-icons";
import {
  faArrowRight,
  faEye,
  faEyeSlash,
} from "@fortawesome/free-solid-svg-icons";
import { finalize } from "rxjs";

import { AuthService } from "../data-access/auth.service";

@Component({
  selector: "app-login",
  imports: [
    ReactiveFormsModule,
    MatButtonModule,
    MatCardModule,
    MatCheckboxModule,
    MatDividerModule,
    MatFormFieldModule,
    MatInputModule,
    MatProgressSpinnerModule,
    MatSnackBarModule,
    FontAwesomeModule,
  ],
  templateUrl: "./login.component.html",
  styleUrl: "./login.component.css",
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class LoginComponent {
  private readonly formBuilder = inject(FormBuilder);
  private readonly authService = inject(AuthService);
  private readonly snackBar = inject(MatSnackBar);

  readonly faGoogle = faGoogle;
  readonly faArrowRight = faArrowRight;
  readonly faEye = faEye;
  readonly faEyeSlash = faEyeSlash;
  readonly showPassword = signal(false);
  readonly isSubmitting = signal(false);
  readonly isGoogleLoading = signal(false);
  readonly loginForm = this.formBuilder.nonNullable.group({
    email: ["", [Validators.required, Validators.email]],
    password: ["", Validators.required],
    keepSignedIn: false,
  });

  togglePassword(): void {
    this.showPassword.update((visible) => !visible);
  }

  submit(): void {
    if (this.loginForm.invalid) {
      this.loginForm.markAllAsTouched();
      this.showNotice(
        "Enter a valid email address and password to continue.",
        "error",
      );
      return;
    }

    this.isSubmitting.set(true);
    this.authService
      .signIn(this.loginForm.getRawValue())
      .pipe(finalize(() => this.isSubmitting.set(false)))
      .subscribe({
        next: (response) => this.showNotice(response.message, "success"),
        error: () =>
          this.showNotice(
            "We could not sign you in. Please try again.",
            "error",
          ),
      });
  }

  continueWithGoogle(): void {
    this.isGoogleLoading.set(true);
    this.authService
      .signInWithGoogle()
      .pipe(finalize(() => this.isGoogleLoading.set(false)))
      .subscribe({
        next: (response) => this.showNotice(response.message, "success"),
        error: () =>
          this.showNotice(
            "Google sign-in is unavailable. Please try again.",
            "error",
          ),
      });
  }

  private showNotice(message: string, kind: "success" | "error"): void {
    this.snackBar.open(message, "Dismiss", {
      duration: 4_000,
      panelClass: ["txniq-snackbar", `txniq-snackbar--${kind}`],
    });
  }
}
