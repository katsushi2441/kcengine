# Kurage Content Engine (kcengine)

Kurage Content Engine is a small OSS framework for agentic content operations:
collect sources, generate original content, enqueue worker jobs, publish through
adapters, and report status to an operations deck.

It is the code architecture behind workflows such as:

```text
kagentreach-style collectors
  -> content pack configuration
  -> generator/transformer
  -> publisher adapters
  -> rqdb4ai queue
  -> kdeck-style goal monitoring
```

This repository is intentionally **content-free**. It should not contain private
articles, posted logs, FTP credentials, API keys, production data, or a specific
site's generated JSON. Application repositories provide data and deployment
configuration.

## Design Goals

- Add a new genre by adding a content pack, not by editing engine code.
- Keep collectors, generators, publishers, and queue management as adapters.
- Let rqdb4ai own queue state and worker execution.
- Let kdeck or any other ops UI own goal scheduling and operational visibility.
- Keep production content and secrets outside the OSS repository.

## Repository Layout

```text
kcengine/                 Python package
  adapters/               collector, generator, publisher, queue adapters
  runtime/                workflow runner and result models
content_packs/            genre/config examples only
configs/                  engine-level config examples
examples/                 runnable examples with fake data
 docs/                    architecture and integration notes
```

## Quick Start

```bash
python3 -m pip install -e .
cp configs/kcengine.sample.yml configs/kcengine.local.yml
kcengine validate content_packs/entertainment.sample.yml
kcengine run content_packs/entertainment.sample.yml --dry-run
```

## Content Packs

A content pack defines **what** to collect and publish. The engine defines **how**
the workflow runs.

```yaml
name: entertainment
label: Entertainment News
collectors:
  - type: google_news_rss
    query: "celebrity OR movie OR urban legend OR occult"
generator:
  type: template
publisher:
  type: json_file
  path: ./output/entertainment_articles.json
queue:
  type: rqdb4ai
  api_url: ${RQDB4AI_API_URL}
```

Production packs can live in private/application repositories. `kcengine` should
not need changes when adding genres such as entertainment, occult, OSS news,
finance, local events, or video candidates.

## What Belongs Outside This Repo

- Generated content and production JSON files
- API keys, OAuth tokens, FTP credentials, SMTP credentials
- Site-specific PHP pages and deployment secrets
- Production posted logs
- Brand-specific content policies that are not reusable

## Status

Initial OSS scaffold. The public API is intentionally small and may evolve.
