# 0010: The API image downloads the embedding model into a volume

*Status: Accepted · Date: 2026-12-15*

## Context

The API embeds each question with the same bge-m3 int8 model that embedded the corpus ([0003](0003-local-bge-m3-no-local-llm.md)). The model is about 570 MB. CI builds the image on every push.

## Options

- **Bake the model into the image:** starts without a network, but the image grows past 1.2 GB, and every CI build downloads the model and pushes the larger layers.
- **Download on first start into a volume:** a 660 MB image and fast CI. The first start needs Hugging Face and takes a few minutes; later starts read the volume.

## Decision

The image has no model. `PARAGRAF_MODEL_DIR=/models` points fastembed at a volume, and the startup hook loads the model, downloading it the first time. The health check allows five minutes for that.

## Consequences

- Deploying needs a named volume for `/models`, or every new container downloads the model again.
- The model version follows the Hugging Face repository; a change there would need a re-ingest. Pinning a revision is the upgrade path if that becomes a concern.
