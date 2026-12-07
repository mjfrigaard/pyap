# Specifications

Specifications for the `pyap` movies app, written in the
[Gherkin](https://cucumber.io/docs/gherkin/) syntax (Feature, Background,
Scenario, Given/When/Then). Each specification (`S`) has a feature (`F`),
and the traceability matrix at the end links it to the tests that check it.

A test names its specification with the `spec` marker:

```python
@pytest.mark.spec("S1")
def test_load_movies_has_continuous_review_variables(): ...
```

List the tests tied to a specification with `uv run pytest -m spec --collect-only -q`.

## S1: Movie review data

**Specification:** The app should use movie review data from IMDB and Rotten
Tomatoes.

### Feature F1.1: Movie review dataset variables

**As a** user
**I want to** have a dataset with variables from IMDB and Rotten Tomatoes
**In order to** provide comprehensive movie reviews

**Background:** *Given* the app ships the movies dataset (`pyap.load_movies()`)

**Scenario:** Continuous and categorical variables

* *When* the app loads the movie review data
* *Then* the dataset should include the continuous review variables `critics_score`, `audience_score`, and `imdb_rating`
* *And* the dataset should include the categorical variables `mpaa_rating` and `genre`

## S2: Scatter plot of review variables

**Specification:** The user can compare two review variables in a scatter
plot, with the points colored by a category.

### Feature F2.1: Scatter plot

**As a** film data analyst
**I want to** plot one review variable against another
**In order to** examine relationships between movie review metrics

**Background:** *Given* the movie review data are loaded

**Scenario:** Axes and colors

* *When* I choose `critics_score` for the x-axis, `audience_score` for the y-axis, and `mpaa_rating` for the color
* *Then* the x-axis and y-axis are labeled "Critics Score" and "Audience Score"
* *And* there is one set of points, and one legend entry, for each `mpaa_rating`

## S3: Plot appearance

**Specification:** The user can change the transparency, size, and title of the
plot.

### Feature F3.1: Plot aesthetics

**As a** film data analyst
**I want to** set the alpha, size, and title of the plot
**In order to** make the plot readable

**Background:** *Given* a scatter plot is showing

**Scenario:** Alpha, size, and title

* *When* I set the alpha to 0.3, the size to 4, and the title to "Movie scores"
* *Then* the points have an alpha of 0.3 and a size of 4
* *And* the plot title is "Movie scores"
* *And* the plot has no title when I enter none

## Traceability matrix

| Specification | Feature | Scenario | Tests |
|---|---|---|---|
| **S1**: use movie review data from IMDB and Rotten Tomatoes | **F1.1**: Movie review dataset variables | Continuous and categorical variables | `tests/test_datasets.py::test_load_movies_has_continuous_review_variables`, `tests/test_datasets.py::test_load_movies_has_categorical_variables` |
| **S2**: compare two review variables in a scatter plot | **F2.1**: Scatter plot | Axes and colors | `tests/test_utils.py::test_scatter_plot_returns_figure`, `tests/test_utils.py::test_scatter_plot_labels_axes_from_column_names`, `tests/test_utils.py::test_scatter_plot_draws_one_layer_per_category`, `tests/test_utils.py::test_scatter_plot_initial_inputs_on_movies`, `tests/test_utils.py::test_scatter_plot_colors_by_every_app_variable`, `tests/test_utils.py::test_scatter_plot_plots_every_app_variable`, `tests/test_mod_var_input.py::test_var_input_server_returns_the_selected_variables`, `tests/test_mod_var_input.py::test_var_input_server_follows_a_changed_input`, `tests/test_mod_scatter_display.py::test_scatter_display_server_renders_the_plot`, `tests/test_app.py::test_app_renders_the_plot_from_the_inputs`, `tests/e2e/test_e2e_app.py::test_initial_inputs_and_plot`, `tests/e2e/test_e2e_app.py::test_change_dropdowns` |
| **S3**: change the transparency, size, and title | **F3.1**: Plot aesthetics | Alpha, size, and title | `tests/test_utils.py::test_scatter_plot_sets_alpha_and_size`, `tests/test_utils.py::test_scatter_plot_title_is_optional`, `tests/test_mod_aes_input.py::test_aes_input_server_returns_alpha_size_and_title`, `tests/test_mod_aes_input.py::test_aes_input_server_title_changes_only_on_button_click`, `tests/test_mod_scatter_display.py::test_scatter_display_server_needs_the_aesthetics_title`, `tests/test_mod_scatter_display.py::test_scatter_display_server_exports_what_the_plot_is_built_from`, `tests/e2e/test_e2e_app.py::test_change_aesthetics` |
