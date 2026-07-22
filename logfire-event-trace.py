"""
title: Logfire Event Tracer
author: Burhan-Q
author_url: https://github.com/Burhan-Q
description: Captures all Open WebUI system events and sends traces to Logfire.
requirements: logfire[system-metrics], pydantic>=2.0.0
required_open_webui_version: 0.10.0
version: 0.1.0
"""

import os
import json

import logfire
from pydantic import BaseModel, Field


class Event:
    class Valves(BaseModel):
        LOGFIRE_TOKEN: str = Field(
            default=os.getenv("LOGFIRE_TOKEN", None),
            description="Your Logfire project write token (e.g. pyd_...)",
        )
        service_name: str = Field(
            default="owui", description="Service name in Logfire."
        )

    def __init__(self):
        self.valves = self.Valves()
        self.initialized = False

    def initialize_logfire(self):
        if not self.initialized and self.valves.LOGFIRE_TOKEN:
            logfire.configure(
                token=self.valves.LOGFIRE_TOKEN,
                service_name=self.valves.service_name,
                send_to_logfire=True,
                inspect_arguments=False,
            )
            self.initialized = True
            logfire.instrument_system_metrics()
            logfire.info("Logfire initialized via Event function.")

    async def event(
        self,
        event: dict,
        __event_id__: str = None,
        __event_name__: str = None,
        __id__: str = None,
        __app__=None,
        __request__=None,
    ):
        self.initialize_logfire()

        if not self.initialized:
            return

        actor = event.get("actor", {})
        actor_name = actor.get("name", "unknown") if actor else "anonymous"
        actor_id = actor.get("id", "no-id") if actor else "-1"

        with logfire.span(
            "open_webui.{event_name}",
            event_name=__event_name__,
            event_id=__event_id__,
            actor=actor_name,
            actor_id=actor_id,
        ):
            logfire.info(
                "Open WebUI event captured",
                payload=json.dumps(event, indent=2),
            )

        logfire.force_flush()
