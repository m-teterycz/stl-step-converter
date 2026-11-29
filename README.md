# STL to STEP Converter

A Python application that reads ASCII and binary STL files, reconstructs planar faces from triangle meshes, and exports the result as STEP geometry. The project includes a graphical interface and implements the parsing and reconstruction work directly rather than delegating the conversion to a CAD library.

## Project Status

The converter is functional and includes a graphical user
interface.

It currently supports ASCII and binary STL parsing,
planar face reconstruction and STEP export.

Curved surface reconstruction is not currently supported.
Some edge cases involving floating-point precision and
geometric reconstruction may also occur.

## Features

- Read ASCII STL files.
- Read binary STL files.
- Validate basic STL structure and parse triangle facets and vertices.
- Detect coplanar triangles and reconstruct planar faces.
- Identify outer face edges.
- Export reconstructed geometry to STEP.
- Provide a graphical interface for using the converter.

## Supported geometry and STEP entities

The current reconstruction workflow supports planar faces and straight edges. The STEP writer currently emits entities including:

- Geometry and topology: `CARTESIAN_POINT`, `VERTEX_POINT`, `DIRECTION`, `VECTOR`, `LINE`, `EDGE_CURVE`, `ORIENTED_EDGE`, `EDGE_LOOP`, `FACE_BOUND`, and `FACE_OUTER_BOUND`.
- Faces and solids: `AXIS2_PLACEMENT_3D`, `PLANE`, `ADVANCED_FACE`, `CLOSED_SHELL`, and `MANIFOLD_SOLID_BREP`.
- STEP document structure and units: `APPLICATION_CONTEXT`, `APPLICATION_PROTOCOL_DEFINITION`, `PRODUCT_CONTEXT`, `PRODUCT`, `PRODUCT_DEFINITION_FORMATION`, `PRODUCT_DEFINITION_CONTEXT`, `PRODUCT_DEFINITION`, `PRODUCT_DEFINITION_SHAPE`, `LENGTH_UNIT`, `PLANE_ANGLE_UNIT`, `SOLID_ANGLE_UNIT`, `UNCERTAINTY_MEASURE_WITH_UNIT`, `GEOMETRIC_REPRESENTATION_CONTEXT`, `ADVANCED_BREP_SHAPE_REPRESENTATION`, and `SHAPE_DEFINITION_REPRESENTATION`.

## Limitations

- Curved surfaces (for example cylinders and spheres) are not reconstructed as analytic STEP surfaces.
- The current reconstruction is intended for geometry that can be represented using planar faces and straight edges.
- STL meshes do not preserve the original CAD feature history, design intent, or exact surface definitions. The converter reconstructs a supported representation from the mesh rather than recovering the original CAD model.
- Coplanar-face detection depends on numerical tolerances. Some meshes may contain small coordinate differences that prevent triangles which appear coplanar from being grouped together.
- STEP export may fail or produce imperfect geometry for unusual, malformed, or numerically awkward meshes. Check the exported model in a CAD application before relying on it.

## Installation

### Requirements

- Python 3.
- Git, if you want to clone the repository.

### Run from source

1. Clone the repository:

   ```bash
   git clone https://github.com/m-teterycz/stl-step-converter.git
   cd stl-step-converter
   ```

2. Create a virtual environment:

   **Windows (PowerShell):**

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the application's third-party dependencies, if any. Once they are identified, list them in a `requirements.txt` file and install them with:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Launch the application from the repository root:

   ```bash
   python main.py
   ```

> **Dependency note:** The launch command above is confirmed by the repository's `main.py`, which imports `gui.window` and calls `window.display()`. The exact package-install command cannot be finalised until the imports inside `core/` and `gui/` have been checked.

## Usage

1. Start the application with `python main.py`.
2. Use the graphical interface to choose an STL file and run the conversion.
3. Open the generated STEP file in a CAD application (for example, FreeCAD) to inspect the reconstructed geometry.

The repository includes STL models at the root that can be used as example inputs, including a cube and a square pyramid.

## Project structure

```text
stl-step-converter/
├── core/       # STL parsing, geometry reconstruction, and STEP generation
├── gui/        # Graphical interface
├── main.py     # Application entry point
├── *.stl       # Example STL input files
├── LICENSE
└── README.md
```

## Background

STL stores a surface as a collection of triangles. It does not retain the original CAD model's faces, edges, constraints, or feature history. Reconstructing planar faces from a triangle mesh therefore involves geometric reasoning and recovering useful topology from the mesh.

This project was built to explore:

- Vector mathematics and linear algebra.
- Mesh topology and graph algorithms.
- Computational geometry and numerical tolerances.
- CAD boundary-representation (B-rep) data structures.
- STEP file structure and Python application design.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
