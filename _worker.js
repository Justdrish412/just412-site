// Temporary launch pause. Revert this pause commit to restore the saved site.
// All paths are covered, including direct About, preview and asset URLs.
const page = "<!doctype html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"utf-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n  <meta name=\"robots\" content=\"noindex, nofollow, noarchive\">\n  <meta name=\"theme-color\" content=\"#171916\">\n  <title>Just412 | Coming soon</title>\n  <style>\n    * { box-sizing: border-box; }\n    body { margin: 0; min-height: 100vh; min-height: 100svh; display: grid; place-items: center; padding: 32px 20px; background: #171916; color: #f6f3eb; font-family: Arial, sans-serif; text-align: center; }\n    main { width: min(100%, 580px); padding: 48px 24px; border: 1px solid #ebbf4b55; }\n    .brand { margin: 0 0 28px; color: #ebbf4b; font-size: 24px; font-weight: 700; letter-spacing: 1px; }\n    h1 { margin: 0 0 20px; font-size: clamp(40px, 9vw, 68px); line-height: 1.1; }\n    .message { margin: 0; color: #dedbce; font-size: 18px; line-height: 1.7; }\n    footer { margin-top: 44px; color: #b8b8aa; font-size: 12px; line-height: 1.7; }\n  </style>\n</head>\n<body>\n  <main>\n    <p class=\"brand\">Just412™</p>\n    <h1>Coming soon.</h1>\n    <p class=\"message\">We’re getting ready for launch.<br>Check back soon.</p>\n    <footer>© 2026 Just412™. All rights reserved.</footer>\n  </main>\n</body>\n</html>\n";

export default {
  async fetch(request) {
    return new Response(request.method === "HEAD" ? null : page, {
      status: 503,
      headers: {
        "Content-Type": "text/html; charset=utf-8",
        "Cache-Control": "no-store, max-age=0",
        "Retry-After": "3600",
        "X-Robots-Tag": "noindex, nofollow, noarchive"
      }
    });
  }
};
