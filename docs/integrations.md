# Integrations

## kagentreach

Use kagentreach or any search system as a collector implementation. Production
adapters can live outside this repository and return `SourceItem` objects.

## rqdb4ai

`kcengine.adapters.queues.enqueue_rqdb4ai` submits application jobs to rqdb4ai.
The app job should import kcengine and run a content pack.

## kdeck

`kcengine.runtime.kdeck.goal_from_content_pack` renders a goal object compatible
with kdeck-style daily target scheduling.

Example:

```bash
kcengine kdeck-goal content_packs/entertainment.sample.yml \
  --function app_jobs.publish_articles_job
```

## Site Rendering

Site-specific PHP/Next/FastAPI/Jekyll rendering stays outside this repository.
Publishers should emit neutral content records or call application webhooks.
