# Free Tiers and Deployment Options

Free tiers are useful for learning and portfolios, but they are not promises. Providers change limits, enforce inactivity rules, and restrict commercial use. Always check current terms before depending on one.

## Static sites and documentation

| Platform | Best use | Practical caution |
|---|---|---|
| [GitHub Pages](https://pages.github.com/) | Portfolios, project pages, documentation | Static content only |
| [Cloudflare Pages](https://pages.cloudflare.com/) | Static frontends and simple functions | Check build and function limits |
| [Netlify](https://www.netlify.com/) | Static apps with forms and serverless functions | Build minutes and bandwidth can become limits |
| [Vercel](https://vercel.com/) | Framework-native frontend deployment | Commercial usage rules and team features matter |

## Lightweight backend and data

| Platform | Best use | Practical caution |
|---|---|---|
| [Cloudflare Workers](https://workers.cloudflare.com/) | Small APIs, edge routing, webhooks | Not a general long-running server model |
| [Supabase](https://supabase.com/) | Postgres, auth, storage, quick prototypes | Free projects can have inactivity behavior depending on current terms |
| [Neon](https://neon.tech/) | Serverless Postgres prototypes | Check storage, branching, and compute limits |
| [Fly.io](https://fly.io/) | Small containerized applications | Billing details have changed over time; verify before deployment |

## Sensible portfolio architecture

A low-cost portfolio stack that is easy to explain:

1. Static frontend on GitHub Pages or Cloudflare Pages.
2. Small API on a serverless platform when needed.
3. Managed Postgres only if the project truly needs persistent shared state.
4. CI with GitHub Actions within free usage limits.
5. A README explaining cost, scaling limits, and what would change in production.

## Warning signs

- You need a credit card before you can experiment safely.
- The free tier hides bandwidth or build-minute limits until after signup.
- Your demo stores secrets or user data without a deletion plan.
- The project cannot be redeployed because setup lives only in a web dashboard.

The goal is not "free forever." The goal is a reproducible project whose cost and operational constraints are explicit.
