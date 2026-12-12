// Only the Studio hostname gets a different root document.
export async function onRequest({ request, env, next }) {
  const url = new URL(request.url);
  if (url.hostname !== "studio.placeauth.com" || url.pathname !== "/" ||
      !["GET", "HEAD"].includes(request.method)) return next();

  url.pathname = "/studio/";
  return env.ASSETS.fetch(new Request(url, request));
}
