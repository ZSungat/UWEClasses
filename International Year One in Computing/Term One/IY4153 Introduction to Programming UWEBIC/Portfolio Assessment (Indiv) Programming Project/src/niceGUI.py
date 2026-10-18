from nicegui import ui

import csvHandler


def build_ui():
    data = {"columns": [], "rows": [], "name": "events.csv"}

    async def on_upload(e):
        text = await e.file.text()
        try:
            data["columns"], data["rows"] = csvHandler.parse_csv(text)
        except ValueError as err:
            ui.notify(str(err), type="negative")
            return
        data["name"] = e.file.name
        table.columns = [{"name": c, "label": c, "field": c}
                         for c in data["columns"]]
        table.rows = data["rows"]
        table.update()

    def on_download():
        if not data["columns"]:
            ui.notify("Upload a CSV first", type="warning")
            return
        text = csvHandler.to_csv_text(data["columns"], data["rows"])
        ui.download.content(text, data["name"])

    ui.upload(on_upload=on_upload, auto_upload=True).props("accept=.csv")
    ui.button("Download CSV", on_click=on_download)
    table = ui.table(columns=[], rows=[], row_key="Event_ID")
