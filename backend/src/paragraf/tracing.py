"""OpenTelemetry traces: a span per step and per LLM call, with token usage.

Off unless configured. LANGFUSE_PUBLIC_KEY and LANGFUSE_SECRET_KEY send them to Langfuse
(LANGFUSE_BASE_URL picks the region, EU by default); OTEL_EXPORTER_OTLP_ENDPOINT, with
OTEL_EXPORTER_OTLP_HEADERS if needed, sends them to any other OTLP/HTTP backend."""

import base64
import os

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from pydantic_ai import Agent

tracer = trace.get_tracer("paragraf")


def setup() -> bool:
    """Install the exporter and instrument the LLM calls; return whether tracing is on."""
    public, secret = os.environ.get("LANGFUSE_PUBLIC_KEY"), os.environ.get("LANGFUSE_SECRET_KEY")
    if public and secret:
        base = os.environ.get("LANGFUSE_BASE_URL", "https://cloud.langfuse.com")
        auth = base64.b64encode(f"{public}:{secret}".encode()).decode()
        exporter = OTLPSpanExporter(
            endpoint=f"{base}/api/public/otel/v1/traces",
            # Version 4 shows traces in Langfuse at once instead of minutes later.
            headers={"Authorization": f"Basic {auth}", "x-langfuse-ingestion-version": "4"},
        )
    elif os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT"):
        exporter = OTLPSpanExporter()  # reads the standard OTEL_EXPORTER_OTLP_* variables
    else:
        return False
    provider = TracerProvider(resource=Resource.create({"service.name": "paragraf"}))
    provider.add_span_processor(BatchSpanProcessor(exporter))
    trace.set_tracer_provider(provider)  # also flushes the last spans when the process exits
    Agent.instrument_all()
    return True
