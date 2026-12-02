# The Moss launch plan

Build a small, credible home for The Moss, then spend the bulk of the effort on its first AI guide. The reader should leave with more confidence and more time for her family.

## Confirmed decisions

| Item | Decision |
| --- | --- |
| Name | The Moss |
| Positioning | A calm space for mom bosses |
| Audience | Smart moms, including business owners, without assumed software expertise |
| Visual direction | Seventies influence, the typography mood of Nobody Wants This, neutral colors and moss greens |
| Voice reference | Natalya Bailey's Deep Strategy Substack |
| Initial articles | Hiring household help; hosting a mom hackathon |
| Evergreen presentation | No publication dates on the two articles; no date-based URLs or timely hooks |
| Guide offer | First unspecified number of readers get it free with email; paid later |
| Domain | None selected or purchased |

## Proposed technical direction

Store source in GitHub and deploy the small static website through Cloudflare Workers Builds. The repository is natalyarockets/the-moss and the Cloudflare Worker is the-moss. Keep articles in editable files and use one shared page design; no custom CMS, accounts, or membership product for launch.

Cloudflare recommends Workers Builds for new Git-connected projects in its [current setup guidance](https://developers.cloudflare.com/pages/get-started/git-integration/). Use the [Workers build settings](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/) and the committed wrangler.json for deployment. GitHub Pages' [usage limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) restrict hosting an online business, making it unsuitable for the intended paid-guide business.

GitHub and Cloudflare are connected. The remote build succeeded; deployment is awaiting the Wrangler configuration fix. Start on the assigned workers.dev address. A purchased domain is deferred.

## Milestone one   Website and credibility

1. Read voice samples and capture a small brand direction. Complete first pass.
2. Draft both articles with actionable worksheets or examples. Complete first pass; founder review pending.
3. Build home, two article pages, and a guide introduction page. Put a short founder introduction on the home page to avoid another writing project.
4. Review the first visual pass and article substance together. Fix concrete issues, then move to the guide.
5. Choose a domain, connect the repository and hosting, and configure page titles, descriptions, share previews, sitemap, redirects, and a useful not-found page.

Completion criterion: a responsive, readable site and two accurate, useful articles that the founder is comfortable publishing. No invented testimonials, personal anecdotes, or readership numbers. Until delivery is connected, guide copy says it is in development and makes no download promise.

## Milestone two   AI guide

Scope this after the website and article pass. The guide should teach an intelligent beginner without assuming familiarity with terminals, file paths, Git, hosting, credentials, or background processes.

Required subjects from the founder: getting comfortable with the CLI and Git, setting up OpenClaw or another persistent agent, and scheduling useful tasks such as email inbox scans. Select and verify the actual tools during guide research rather than locking in a platform now.

1. Establish the reader's starting point and one useful outcome.
2. Choose supported operating systems, email provider, agent, budget, and hosting approach.
3. Build and test the full walkthrough, including prerequisites, costs, permissions, recovery, and stopping scheduled work.
4. Write the guide and companion checklists with screenshots and explained commands.
5. Have a beginner follow it, correct points of confusion, and export a readable, linked PDF.

Completion criterion: a reader can reproduce the promised workflow, understand what runs and when, review its output, and turn it off. A scheduled read-only inbox digest is a candidate first outcome; autonomous sending or deleting requires separate deliberate treatment.

## Milestone three   Delivery and launch

1. Select the free allocation and eventual price.
2. Select email delivery and checkout services that can support both free and paid access without rebuilding the site.
3. Publish clear offer terms. Proposed unit: one free claim per verified email address, with repeat retrieval permitted. Email addresses are a practical identifier, not proof of a unique human.
4. If the free cap is strict, enforce eligibility on the server or commerce platform with an atomic allocation; do not rely on a browser counter. Define failed-delivery retries and how existing free readers retain access.
5. Separate the guide delivery request from optional ongoing marketing signup. Add a privacy notice that describes the actual services and data use.
6. Test signup, confirmation, delivery, duplicate requests, exhausted free allocation, paid checkout, refunds, and mobile accessibility as applicable.
7. Launch to a small initial audience. Track successful delivery, reader completion, questions, and willingness to pay. Free claims validate interest and usability, not paid demand.

## Decisions to collect when needed

- Domain and final hosting choice; repository/account access.
- Whether the hiring article should target a particular country. Its current legal-resource paragraph is explicitly US-specific.
- Final font and licensing; founder bio and optional photo.
- Free allocation, later price, and whether the switch is automatic or manual. Do not advertise an exact automatic cap before implementing one.
- Email and checkout accounts; support contact and business identity for launch.
- Guide operating systems, email provider, and software budget during guide scoping.

## Scope control

Defer memberships, a large blog archive, elaborate logo development, custom checkout, reader accounts, and additional products. Revisit only if a launch requirement actually needs them.
