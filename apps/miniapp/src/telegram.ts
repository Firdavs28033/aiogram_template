type TelegramWebApp = {
  initData: string;
  colorScheme: "light" | "dark";
  ready(): void;
  expand(): void;
  onEvent(name: string, callback: () => void): void;
  offEvent(name: string, callback: () => void): void;
  contentSafeAreaInset?: { top: number; bottom: number; left: number; right: number };
};
declare global {
  interface Window {
    Telegram?: { WebApp?: TelegramWebApp };
  }
}
export function telegram() { return window.Telegram?.WebApp; }
export function setupTelegram() {
  const app = telegram();
  const update = () => {
    document.documentElement.dataset.theme = app?.colorScheme ??
      (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    const safe = app?.contentSafeAreaInset;
    if (safe) {
      for (const side of ["top", "bottom", "left", "right"] as const) {
        document.documentElement.style.setProperty("--safe-" + side, safe[side] + "px");
      }
    }
  };
  update();
  app?.ready();
  app?.expand();
  app?.onEvent("themeChanged", update);
  app?.onEvent("contentSafeAreaChanged", update);
  return () => {
    app?.offEvent("themeChanged", update);
    app?.offEvent("contentSafeAreaChanged", update);
  };
}
