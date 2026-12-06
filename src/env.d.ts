import 'astro/astro-jsx';

interface ImportMetaEnv {
  readonly CLOUDFLARE_ANALYTICS_TOKEN: string;
  readonly PHONE_NUMBER: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}

declare global {
  namespace JSX {
    // type Element = astroHTML.JSX.Element; // We want to use this, but it is defined as any.
    type Element = HTMLElement;
  }
}
