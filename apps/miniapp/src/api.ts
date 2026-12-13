import { telegram } from "./telegram";

export type Task = { id: number; title: string; completed: boolean; created_at: string };
export type User = { id: number; first_name: string; username: string | null };
export async function request<T>(url: string, options: RequestInit = {}): Promise<T> {
  const controller = new AbortController();
  const timer = window.setTimeout(() => controller.abort(), 15000);
  try {
    const response = await fetch("/api" + url, {
      ...options,
      signal: controller.signal,
      headers: {
        "Content-Type": "application/json",
        Authorization: "tma " + (telegram()?.initData ?? ""),
      },
    });
    if (!response.ok) {
      const data = await response.json().catch(() => null);
      throw new Error(typeof data?.detail === "string" ? data.detail : "Unable to save. Please try again.");
    }
    if (response.status === 204) return undefined as T;
    return await response.json() as T;
  } catch (error) {
    if (error instanceof DOMException && error.name === "AbortError") {
      throw new Error("Connection timed out. Check your internet and try again.");
    }
    throw error;
  } finally { window.clearTimeout(timer); }
}
