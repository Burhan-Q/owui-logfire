# ![image](https://avatars.githubusercontent.com/u/110818415?s=40&v=4) Pydantic Logfire Tracing

**IMPORTANT**: Open WebUI v0.10.0 or newer is required to use Event Functions

## Overview

A function to create traces to [Pydantic Logfire](https://github.com/pydantic/logfire) from [Open WebUI](https://github.com/open-webui/open-webui) events. Changes to OWUI are tracked and can be queried using the Pydantic Logfire web portal. All [OWUI events from the catalog](https://docs.openwebui.com/features/extensibility/plugin/functions/event/#the-event-catalog) are added as traces.

![image](https://community.s3.openwebui.com/uploads/users/6aee75c4-ff7b-4563-8eaf-9807e3e919a7/2026/07/82d6c63a-2dde-44a9-9897-20587a679076.png)

## Setup

1. Ensure you’re using Open WebUI v0.10.0 or newer

2. Follow the directions for getting started with Pydantic Logfire: https://pydantic.dev/docs/logfire/get-started/

3. Sign into Logfire https://logfire.pydantic.dev

4. Create a new project

5. Generate a Write Token and add it to your Open WebUI environment variables:

    ```
    LOGFIRE_TOKEN={YOUR-TOKEN}
    ```

   or, use the Function Valves to add your token and to configure the project to send the traces to.

6. Navigate to your Logfire project, and select the “Live” view, then create a new chat, add a user, update permissions, etc., and a trace will be added to the Logfire Live view.

7. Use the Logfire UI or SQL queries to filter events and track changes.
