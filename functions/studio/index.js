// Redirect public legacy links only. Keep the ASSETS document available to the root function.
export function onRequest({ request, next }) {
  const url = new URL(request.url);
  if (!["placeauth.com", "www.placeauth.com", "studio.placeauth.com"].includes(url.hostname) ||
      !["/studio", "/studio/","/studio/index.html"].includes(url.pathname) ||
      !["GET", "HEAD"].includes(request.method)) return next();

  const target = new URL("https://studio.placeauth.com/");
  target.search = url.search;
  return Response.redirect(target.href, 301);
}
