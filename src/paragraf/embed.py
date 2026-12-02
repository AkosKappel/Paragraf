"""bge-m3 dense embeddings, run locally as int8 ONNX (docs/decisions/0003)."""

import os
from collections.abc import Iterable
from functools import cache

import numpy as np
from fastembed import TextEmbedding
from fastembed.common.model_description import ModelSource, PoolingType

MODEL = "Xenova/bge-m3"
DIMENSIONS = 1024
# Long provisions cost quadratic attention time on the CPU. Spec strategy 2 (chunks per
# odsek) removes most truncation; raise this only if the eval shows it matters.
MAX_TOKENS = 1024

TextEmbedding.add_custom_model(
    model=MODEL,
    pooling=PoolingType.CLS,
    normalization=True,
    sources=ModelSource(hf=MODEL),
    dim=DIMENSIONS,
    model_file="onnx/model_int8.onnx",
)


@cache
def _model() -> TextEmbedding:
    cache_dir = os.environ.get("PARAGRAF_MODEL_DIR", "data/models")
    model = TextEmbedding(MODEL, cache_dir=cache_dir, threads=4)
    model.model.tokenizer.enable_truncation(MAX_TOKENS)
    return model


def embed(texts: Iterable[str]) -> list[np.ndarray]:
    return list(_model().embed(texts, batch_size=8))
