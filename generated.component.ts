import { Component } from '@angular/core';

@Component({
  standalone: true,
  selector: 'app-login-card',
  template: `
    <div class="flex items-center justify-center min-h-screen" style="background:#f9fafb">
      <div class="p-6 shadow-lg backdrop-blur-md bg-white/70" style="border-radius:12px; font-family:Inter">
        <h2 style="color:#111827" class="text-xl mb-4">Login</h2>
        <input class="border p-2 w-full mb-4" placeholder="Email" />
        <input type="password" class="border p-2 w-full mb-4" placeholder="Password" />
        <button class="px-4 py-2 text-white" style="background:#6366f1; border-radius:12px">
          Login
        </button>
      </div>
    </div>
  `,
  styles: [`
    :host {
      --color-primary: #6366f1;
      --color-surface: #f9fafb;
      --color-text: #111827;
      --radius-md: 12px;
      font-family: Inter;
    }
  `]
})
export class LoginCardComponent {}