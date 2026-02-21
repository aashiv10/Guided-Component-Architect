import sdk from "@stackblitz/sdk";

export async function embedAngularPreview(code: string, elementId: string) {
  const files: Record<string, string> = {
    "angular.json": `{
      "$schema": "./node_modules/@angular/cli/lib/config/schema.json",
      "version": 1,
      "projects": {
        "app": {
          "projectType": "application",
          "root": "",
          "sourceRoot": "src",
          "architect": {
            "build": {
              "options": { "outputPath": "dist/app", "index": "src/index.html", "main": "src/main.ts", "polyfills": [], "tsConfig": "tsconfig.json", "assets": ["src/favicon.ico", "src/assets"], "styles": ["src/styles.css"], "scripts": [] }
            },
            "serve": { "options": { "buildTarget": "app:build" } }
          }
        }
      }
    }`,
    "package.json": `{
      "name": "preview",
      "private": true,
      "dependencies": {
        "@angular/animations": "^17.0.0",
        "@angular/common": "^17.0.0",
        "@angular/compiler": "^17.0.0",
        "@angular/core": "^17.0.0",
        "@angular/forms": "^17.0.0",
        "@angular/platform-browser": "^17.0.0",
        "@angular/platform-browser-dynamic": "^17.0.0",
        "rxjs": "^7.8.0",
        "tslib": "^2.6.0",
        "zone.js": "^0.14.0"
      },
      "devDependencies": {
        "typescript": "^5.2.2"
      }
    }`,
    "tsconfig.json": `{
      "compilerOptions": {
        "target": "ES2022",
        "useDefineForClassFields": false,
        "module": "ES2022",
        "moduleResolution": "Bundler",
        "strict": true,
        "skipLibCheck": true
      }
    }`,
    "src/index.html": `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Preview</title></head><body><app-root></app-root></body></html>`,
    "src/styles.css": `body{margin:0;font-family:Inter,system-ui,Arial,sans-serif}`,
    "src/main.ts": `
import { bootstrapApplication } from '@angular/platform-browser';
import { AppComponent } from './app/app.component';

bootstrapApplication(AppComponent).catch(console.error);
`.trim(),
    "src/app/app.component.ts": `
import { Component } from '@angular/core';
import { LoginCardComponent } from './generated.component';

@Component({
  standalone: true,
  selector: 'app-root',
  imports: [LoginCardComponent],
  template: \`
    <app-login-card></app-login-card>
  \`
})
export class AppComponent {}
`.trim(),
    "src/app/generated.component.ts": code
  };

  await sdk.embedProject(
    elementId,
    {
      title: "Angular Preview",
      description: "Generated component preview",
      template: "node",
      files
    },
    {
      openFile: "src/app/generated.component.ts",
      view: "preview",
      hideDevTools: true
    }
  );
}