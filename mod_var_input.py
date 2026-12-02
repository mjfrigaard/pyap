from shiny import module, reactive, ui


@module.ui
def var_input_ui():
    return ui.TagList(
        ui.input_select(
            "y",
            "Y-axis:",
            choices={
                "imdb_rating": "IMDB rating",
                "imdb_num_votes": "IMDB number of votes",
                "critics_score": "Critics Score",
                "audience_score": "Audience Score",
                "runtime": "Runtime",
            },
            selected="audience_score",
        ),
        ui.input_select(
            "x",
            "X-axis:",
            choices={
                "imdb_rating": "IMDB rating",
                "imdb_num_votes": "IMDB number of votes",
                "critics_score": "Critics Score",
                "audience_score": "Audience Score",
                "runtime": "Runtime",
            },
            selected="critics_score",
        ),
        ui.input_select(
            "z",
            "Color by:",
            choices={
                "title_type": "Title Type",
                "genre": "Genre",
                "mpaa_rating": "MPAA Rating",
                "critics_rating": "Critics Rating",
                "audience_rating": "Audience Rating",
            },
            selected="mpaa_rating",
        ),
        ui.input_slider("alpha", "Alpha:", min=0.0, max=1.0, value=0.4, step=0.05),
        ui.input_slider("size", "Size:", min=1, max=5, value=3),
        ui.input_text(
            "plot_title",
            "Plot title",
            placeholder="Enter text to be used as plot title",
        ),
        ui.input_action_button("update_plot_title", "Update plot title"),
    )


@module.server
def var_input_server(input, output, session):
    # only updates title when button is clicked, runs on init with empty string
    @reactive.calc
    @reactive.event(input.update_plot_title, ignore_none=False, ignore_init=False)
    def plot_title():
        return input.plot_title().title()

    @reactive.calc
    def selected():
        return {
            "x": input.x(),
            "y": input.y(),
            "z": input.z(),
            "alpha": input.alpha(),
            "size": input.size(),
            "title": plot_title(),
        }

    return selected
