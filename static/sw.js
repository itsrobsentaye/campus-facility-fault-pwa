"use strict";

const CACHE_NAME = "cffrmms-shell-v1";
const APP_SHELL = [
  "/offline/",
  "/manifest.json",
  "/static/maintenance/css/app.css",
  "/static/maintenance/js/app.js",
  "/static/icons/icon-192.png",
  "/static/icons/icon-512.png"
];
const BOOTSTRAP_ASSETS = [
  "https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css",
  "https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js",
  "https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css"
];

self.addEventListener("install", (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    await cache.addAll(APP_SHELL);
    await Promise.all(BOOTSTRAP_ASSETS.map(async (assetUrl) => {
      try {
        const response = await fetch(assetUrl, { mode: "cors", cache: "reload" });
        if (response.ok) await cache.put(assetUrl, response);
      } catch (_) {
        // A missing CDN connection must not prevent the app shell installing.
      }
    }));
    await self.skipWaiting();
  })());
});

self.addEventListener("activate", (event) => {
  event.waitUntil((async () => {
    const cacheNames = await caches.keys();
    await Promise.all(cacheNames
      .filter((name) => name.startsWith("cffrmms-shell-") && name !== CACHE_NAME)
      .map((name) => caches.delete(name)));
    await self.clients.claim();
  })());
});

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET") return;

  const requestUrl = new URL(request.url);
  const isAppAsset = requestUrl.origin === self.location.origin &&
    (requestUrl.pathname.startsWith("/static/") ||
      requestUrl.pathname === "/manifest.json");
  const isBootstrapAsset = requestUrl.origin === "https://cdn.jsdelivr.net";

  if (request.mode === "navigate") {
    event.respondWith((async () => {
      try {
        return await fetch(request);
      } catch (_) {
        return (await caches.match("/offline/")) || Response.error();
      }
    })());
    return;
  }

  if (isAppAsset || isBootstrapAsset) {
    event.respondWith((async () => {
      const cached = await caches.match(request);
      if (cached) return cached;
      try {
        const response = await fetch(request);
        if (response.ok || response.type === "opaque") {
          const cache = await caches.open(CACHE_NAME);
          await cache.put(request, response.clone());
        }
        return response;
      } catch (error) {
        return Response.error();
      }
    })());
  }
});
