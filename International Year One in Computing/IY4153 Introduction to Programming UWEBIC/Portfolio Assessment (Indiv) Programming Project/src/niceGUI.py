from nicegui import ui

import csvHandler


def build_ui():
    dark_mode = ui.dark_mode()

    def change_theme():
        dark_mode.toggle()
        is_dark = dark_mode.value
        theme_button.props(f'icon={"dark_mode" if is_dark else "light_mode"}')
        ui.notify("Dark Mode" if is_dark else "Light Mode")

    data = {"columns": [], "rows": [], "name": "events.csv"}

    async def uploadCSV(e):
        if not e.file.name.lower().endswith(".csv"):
            ui.notify("Please upload a CSV file", type="negative")
            return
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


    with ui.header().classes("items-center gap-2").style("background:#1B2433"):
        ui.label("Society Events Planner").classes("text-lg font-bold grow")
        csvUploader = ui.upload(on_upload=uploadCSV, auto_upload=True).props("accept=.csv").classes("hidden")
        ui.button("Upload CSV", on_click=lambda: csvUploader.run_method("pickFiles")).props("no-caps color=blue-grey-8")
        theme_button = ui.button(icon="light_mode", on_click=change_theme).props("outline round no-caps color=lime-400")

        # ui.button("Download CSV", on_click=on_download).props("no-caps color=blue-grey-8")

    with ui.tabs().classes('bg-transparent') as tabs:
        tabFiles = ui.tab('Files')
        tabView = ui.tab('View')
        tabEdit = ui.tab('Edit')
    with ui.tab_panels(tabs, value=tabFiles).classes('w-full bg-transparent'):
        with ui.tab_panel(tabFiles):
            
            ui.add_css("""
            .csv-drop .q-uploader__header { background: transparent; color: var(--color-red-50);}
            """)
            with ui.column().classes("csv-drop w-2/5 gap-1 text-center"):
                uploader = ui.upload(
                    label="Drop a .csv file here",
                    on_upload=uploadCSV,
                    auto_upload=True,
                ).props("accept=.csv").classes("outline-2 outline-offset-2  outline-dashed w-full ")

        with ui.tab_panel(tabView):
            table = ui.table(columns=[], rows=[], row_key="Event_ID")
        with ui.tab_panel(tabEdit):
            print("test")
            

