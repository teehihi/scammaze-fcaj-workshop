---
title: "Run the game locally"
weight: 5
chapter: false
pre: " <b> 5.5. </b> "
---

1. Install workspace packages and supply the same three nonsecret inputs from step 07 in **apps/game/.env.local**; do not commit that file. Because the deployed allowlist uses localhost:5175, start Vite with that exact port.
2. At repo root run:

~~~bash
pnpm install --frozen-lockfile
pnpm --filter @scammaze/game exec vite --port 5175 --strictPort
~~~

Open **http://localhost:5175/**. The sign-in control only appears when all three config values are usable; without them, guest gameplay still works. Use separate browser profiles for local testing; another physical device cannot reach your localhost and should use the stable HTTPS demo instead.
