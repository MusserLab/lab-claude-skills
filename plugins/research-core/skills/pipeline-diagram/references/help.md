# Pipeline Diagram

Pipeline Diagram, included in Research Core, turns a description of an analysis workflow into a figure showing its steps,
inputs, outputs and important decisions. It is useful for explaining methods, preparing a talk or
understanding how several scripts fit together.

Provide the analysis scripts. The agent records their steps, files and decisions in a small text
specification and uses the bundled renderer to create PNG, PDF and SVG figures. An optional detail
view shows each step's files and parameters. Rendering needs Python with Matplotlib and PyYAML.
The diagram reflects the specification; it does not run the analysis or validate the method.

Try: "Draw the steps and files in this analysis." Or: "Add a detail view showing the filtering
choices."
