from .utils import load_design_system

def generate_component(user_prompt: str) -> str:
    tokens = load_design_system()

    primary = tokens["colors"]["primary"]
    surface = tokens["colors"]["surface"]
    text = tokens["colors"]["text"]
    radius = tokens["borderRadius"]["md"]
    font = tokens["font"]["family"]

    return f"""
import {{ Component }} from '@angular/core';

@Component({{
  standalone: true,
  selector: 'app-login-card',
  template: `
    <div class="flex items-center justify-center min-h-screen" style="background:{surface}">
      <div class="p-6 shadow-lg backdrop-blur-md bg-white/70" style="border-radius:{radius}; font-family:{font}">
        <h2 style="color:{text}" class="text-xl mb-4">Login</h2>
        <input class="border p-2 w-full mb-4" placeholder="Email" />
        <input type="password" class="border p-2 w-full mb-4" placeholder="Password" />
        <button class="px-4 py-2 text-white" style="background:{primary}; border-radius:{radius}">
          Login
        </button>
      </div>
    </div>
  `,
  styles: [`
    :host {{
      --color-primary: {primary};
      --color-surface: {surface};
      --color-text: {text};
      --radius-md: {radius};
      font-family: {font};
    }}
  `]
}})
export class LoginCardComponent {{}}
""".strip()