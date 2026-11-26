# SCAMMAZE FCAJ Workshop

Bilingual First Cloud AI Journey internship report and Hugo Theme Learn workshop for [SCAMMAZE](https://github.com/teehihi/scam-maze). The game and landing page are maintained in that separate repository.

## Run locally

Install [Hugo Extended 0.134.3](https://github.com/gohugoio/hugo/releases/tag/v0.134.3). The theme is included in the checkout.

```bash
hugo version
hugo server
```

Open the URL Hugo prints. English is the default and Vietnamese is available through the sidebar selector.

## Validate and publish

With Python 3.10 or later, run this from the repository root.

```bash
hugo --minify --panicOnWarning
python3 scripts/check-site.py public
```

The [Hugo workflow](.github/workflows/hugo.yml) builds and checks pull requests. The deploy job uploads the built site to GitHub Pages on `main`. A repository administrator needs to select **Settings → Pages → GitHub Actions** on an eligible plan. GitHub Free personal accounts require a public repo for Pages. Eligible private-repo plans include GitHub Pro, Team and qualifying Enterprise plans. Check the publishing audience before adding personal evidence. [GitHub Pages workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

The workshop is published on [GitHub Pages](https://teehihi.github.io/scammaze-fcaj-workshop/). The repository is private and the rendered report is public. [Verified deployment run](https://github.com/teehihi/scammaze-fcaj-workshop/actions/runs/45867116631)

## Maintain the report

Edit each `_index.md` and its matching `_index.vi.md` together. Start with the [content status](docs/CONTENT_STATUS.md), [FCAJ checklist](docs/FCAJ_REQUIREMENTS_CHECKLIST.md), and [personal inputs](docs/PERSONAL_INPUT_REQUIRED.md). Use the [evidence checklist](docs/EVIDENCE_CHECKLIST.md) for attachments. The [submission summary](submission/summary.md) and [draw.io checklist](submission/architecture-drawio-checklist.md) are editable drafts.

Template and theme attribution are recorded in [template customization](docs/TEMPLATE_CUSTOMIZATION.md) and the [Hugo Theme Learn license](themes/hugo-theme-learn/LICENSE.md).
