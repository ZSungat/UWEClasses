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

    # Refreshes every call, https://nicegui.io/documentation/refreshable
    @ui.refreshable
    def _event_update_table():
        ui.table(
            columns=[{"name": c, "label": c, "field": c} for c in data["columns"]],
            rows=data["rows"],
            row_key="Event_ID",
        )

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

        _event_update_table.refresh()
        ui.notify(f"Loaded {len(data['rows'])} events", type="positive")
        # tabs.set_value(tabView)               #Switching into view tab, idk if i want to instanly make it switch tab when uploading the csv file yet.


    async def editCSV(e):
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
        _event_update_table()

    
    ui.add_css("""
        .csv-drop .q-uploader__header { background: transparent; color: inherit; }
    """)

    with ui.header().classes("items-center gap-2").style("background:#1B2433"):
        ui.label("Society Events Planner").classes("text-lg font-bold grow")
        csvUploader = ui.upload(on_upload=uploadCSV, multiple=True, auto_upload=True).props("accept=.csv").classes("hidden")
        ui.button("Upload CSV", on_click=lambda: csvUploader.run_method("pickFiles")).props("no-caps color=blue-grey-8")
        theme_button = ui.button(icon="light_mode", on_click=change_theme).props("outline round no-caps color=lime-400")




    # The tabs. currently i did three tabs, to seperate the uploding/viewing/editing, i might add more tabs in the future.For example: the charts tab that shows Matplotlib implementaion. 
    # 
    with ui.tabs().classes('bg-transparent') as tabs:
        tabFiles = ui.tab('Files')
        tabView = ui.tab('View')
        tabEdit = ui.tab('Edit')

    with ui.tab_panels(tabs, value=tabFiles).classes("w-full bg-transparent"):
        with ui.tab_panel(tabFiles):
            
            with ui.column().classes("csv-drop w-2/5 gap-1 text-center"):
                ui.upload(
                    label="Drop a .csv file here",
                    on_upload=uploadCSV,
                    auto_upload=True,
                ).props("accept=.csv").classes("outline-2 outline-offset-2 outline-dashed w-full")
        
        with ui.tab_panel(tabView):
            _event_update_table()
            
        with ui.tab_panel(tabEdit):
            _event_update_table()