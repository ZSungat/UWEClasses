from nicegui import ui

import csvHandler


def build_ui():
    dark_mode = ui.dark_mode()
    theme_button = ui.button(icon="light_mode").props('outline round').classes('shadow-lg')

    def change_theme():
        dark_mode.toggle()
        theme_button.props('icon=dark_mode' if dark_mode.value else 'icon=light_mode')
    
    theme_button.on_click(change_theme).on_click(lambda: ui.notify('Dark Mode' if dark_mode.value else 'Light Mode')).classes('fixed top-4 right-4 z-50')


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

