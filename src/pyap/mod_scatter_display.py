from shiny import module, render, ui

from pyap.utils import scatter_plot


@module.ui
def scatter_display_ui():
    return ui.TagList(
        ui.output_plot("scatterplot"),
        ui.hr(),
        ui.p(
            ui.em(
                "The code for this Shiny application comes from ",
                ui.a(
                    "Building Web Applications with Shiny",
                    href="https://rstudio-education.github.io/shiny-course/",
                ),
            )
        ),
    )


@module.server
def scatter_display_server(input, output, session, df, var_inputs):
    @render.plot
    def scatterplot():
        vals = var_inputs()
        return scatter_plot(
            df=df,
            x_var=vals["x"],
            y_var=vals["y"],
            col_var=vals["z"],
            alpha_var=vals["alpha"],
            size_var=vals["size"],
            title=vals["title"],
        )
