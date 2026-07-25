import { Routes } from "@angular/router";

export const routes: Routes = [
  {
    path: "",
    loadComponent: () =>
      import("./features/auth/login/login.component").then(
        (module) => module.LoginComponent,
      ),
    title: "TxnIQ — Sign in",
  },
  { path: "**", redirectTo: "" },
];
