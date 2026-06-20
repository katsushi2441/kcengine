# Architecture

Kurage Content Engine separates reusable workflow code from application-specific
content and deployment.

```text
Collectors
  kagentreach-like search, RSS, platform APIs, or custom adapters

Content Pack
  genre configuration, queries, labels, tags, templates, output adapter

Generator
  creates original content records from source metadata

Publisher
  writes JSON, calls webhooks, posts to application APIs, or triggers deploys

Queue Adapter
  submits jobs to rqdb4ai

Ops Deck
  kdeck or another UI monitors goals, queues, retries, and worker results
```

## Core Boundary

`kcengine` owns reusable primitives:

- content pack schema
- collectors and adapter interfaces
- generator interfaces
- publisher interfaces
- rqdb4ai enqueue helper
- kdeck goal rendering helper
- local CLI for validation and dry runs

Application repositories own production concerns:

- real content packs
- generated JSON/content
- site rendering code
- credentials and deployment config
- production worker modules
- posted logs

## Adding a Genre Without Changing kcengine

1. Create a new content pack in the application repository.
2. Point collectors at the new topic/search sources.
3. Configure generator templates and tags.
4. Configure a publisher output path or webhook.
5. Register an application job function with rqdb4ai/kdeck.

The engine code should not change unless a new adapter type is needed.
