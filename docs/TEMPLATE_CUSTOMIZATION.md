# Template customization

The [FCAJ workshop template](https://github.com/thienluhoan/fcj-workshop-template/tree/c49d6013b9339beee033cfb09bf97e6690180511) is the source for structure, theme and assets. That revision tracks the Hugo Theme Learn files directly, despite a stale `.gitmodules` entry. Its generated `public` path is an unmapped Git link. Both the theme and required static assets are committed here. A clean clone requires no submodule initialization.

- Retained the seven report directories, bilingual `_index` convention, `weight`, `chapter` and sidebar prefixes. Kept the original `5.1-Workshop-overview` and `5.2-Prerequiste` paths. Replaced sample-only VPC lessons with SCAMMAZE lessons and added the confirmed third event.
- Retained the AWS-themed colors, logo, favicons, fonts, shortcodes, and Learn navigation. Removed the sample avatar, sample diagrams, sample AWS screenshots, theme example site, and inherited analytics and build-date footer. Kept the [Learn MIT license](../themes/hugo-theme-learn/LICENSE.md) and credits. The upstream report repository has no separate root-level license. Third-party marks retain their original attribution.
- Updated the logo and 404 image to honor the base path, and fixed Learn’s previous/next calculation at the report boundary. Search indexes are generated per language. Search matches Unicode terms and renders results as text.
- The anticipated Pages base path is `/scammaze-fcaj-workshop/`. Local builds can override the base URL. Keep internal image and asset references base-aware when adding material.
- Replaced the template’s forced orphan-branch publishing with the Pages artifact workflow. Pull requests run read-only validation. Only the default branch deploys.
- Keep group draft technical content paired by language. Update the appropriate individual pages with factual owner input and approved evidence. Use the status conventions in [CONTENT_STATUS.md](CONTENT_STATUS.md).
