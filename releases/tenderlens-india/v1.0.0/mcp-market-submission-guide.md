# MCP Market Submission & GitHub Sync Guide — TenderLens India (`v1.0.0`)

Follow these exact steps when ready to publish after owner review:

## Step 1: Push to Private GitHub Repository
1. Ensure all changes in `karyapilot-skills` are committed locally on `main`.
2. Create a **PRIVATE** GitHub repository named `karyapilot-skills` (default branch: `main`).
3. Push `main` to the private remote (do **not** make the repository public).

## Step 2: Add Skill to MCP Market (`https://mcpmarket.com/sell`)
1. Sign in to your **MCP Market Seller Workspace** (`https://app.mcpmarket.com/`).
2. Choose **Add / Sell Skill**:
   - **Option A (Private GitHub Sync — Check Availability):** During GitHub authorization, verify whether your MCP Market Seller account supports syncing from a **private** repository (`.agents/skills/tenderlens-india/SKILL.md`).
   - **Option B (Authorized Archive / Bundle Upload — Recommended if Private Sync Unavailable):** Upload `releases/tenderlens-india/tenderlens-india-v1.0.0.zip` (or ensure all `references/` and `assets/` files are included alongside `SKILL.md` so buyers receive the complete package without exposing your private factory repo).
3. Paste the listing copy from `releases/tenderlens-india/v1.0.0/marketplace-listing.md`:
   - Name: `TenderLens India`
   - Tagline, Short Description, Full Description, Category, and Tags.
4. Set pricing to **\$19 USD** (introductory launch) / **\$29 USD** (standard) — **do not publish without explicit separate owner authorization for external publication**.
5. Upload preview cards created from the Listing Preview Image Brief.
6. Click **Publish** to transition status from `READY TO PUBLISH` → `PUBLISHED`.
