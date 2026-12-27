# Meta Muse Image 2.0 (`muse-image-2`) Batch Texture & Catalog Starter

Batch generate 3D textures, game cutouts, and ecommerce variations at **`$0.005` (1K)** and **`$0.007` (2K)** with **up to 10 reference images at `$0` extra surcharge** via [ClipRelay AI](https://cliprelayai.com/models/muse-image-2) (`$0/mo`, `0%` top-up fee, `100%` auto-refund on failure).

- **Live model page & pricing:** https://cliprelayai.com/models/muse-image-2
- **10-reference batch cost guide:** https://cliprelayai.com/blog/meta-muse-image-2-api-pricing-multi-ref-guide
- **Remote MCP server:** `https://cliprelayai.com/mcp`

## Specs & Pricing

| Resolution | Rate / Image | Reference Fee | Whole Images / $10 |
| --- | ---: | ---: | ---: |
| `1k` | **$0.005** | **$0** (up to 10 refs) | **2,000** |
| `2k` | **$0.007** | **$0** (up to 10 refs) | **1,428** |

- Aspect ratios (10): `1:1`, `2:3`, `3:2`, `4:3`, `3:4`, `16:9`, `9:16`, `21:9`, `4:5`, `5:4`
- Outputs per request: `n=1..4`

## Quickstart

```bash
pip install requests
export CLIPRELAY_API_KEY="sk-your-key"
python batch_generate.py --csv assets.csv --dry-run
python batch_generate.py --csv assets.csv --out ./outputs
```

## Remote MCP (Cursor / Claude Code / Windsurf)

Copy `mcp-config.json` into your MCP client settings and replace `YOUR_CLIPRELAY_API_KEY`.

## License

MIT — see [LICENSE](./LICENSE).
