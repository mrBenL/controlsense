import pathlib
src = pathlib.Path("app.py.recovered").read_text()

old_blocks = 'with gr.Blocks(title="Lacunae ControlSense") as app:'
new_blocks = (
    'with gr.Blocks(\n'
    '    title="Lacunae ControlSense",\n'
    '    theme=gr.themes.Soft(\n'
    '        primary_hue="blue",\n'
    '        secondary_hue="slate",\n'
    '        font=[gr.themes.GoogleFont("IBM Plex Sans"), "sans-serif"],\n'
    '    ),\n'
    '    css=CUSTOM_CSS,\n'
    ') as app:'
)
assert src.count(old_blocks) == 1, "Blocks line not found exactly once"

old_launch = '''    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True,
        favicon_path=None,
        theme=gr.themes.Soft(
            primary_hue="blue",
            secondary_hue="slate",
            font=[gr.themes.GoogleFont("IBM Plex Sans"), "sans-serif"],
        ),  # Lacunae ControlSense
        css=CUSTOM_CSS,
    )'''
new_launch = '''    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True,
        favicon_path=None,
    )'''
assert src.count(old_launch) == 1, "launch block not found exactly once"

src = src.replace(old_blocks, new_blocks).replace(old_launch, new_launch)
pathlib.Path("app.py").write_text(src)
print("app.py rebuilt from recovered copy with theme/css moved onto gr.Blocks().")
