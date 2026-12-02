# Biobb Chemistry changelog

## [Unreleased]

## What's new in version [5.4.1](https://github.com/bioexcel/biobb_chemistry/releases/tag/v5.4.1)?

### Changes

* [FIX] `reduce_remove_hydrogens`: with `raise_error` enabled, the block no longer fails on the exit code 255 that `reduce -Trim` always returns (reduce only sets its return code in the optimization step, which `-Trim` skips). The code is checked after the output file, so a real failure still raises.

## What's new in version [5.4.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v5.4.0)?

### Changes

* [UPDATE] Update to biobb_common 5.4.0.
* [FEATURE] `acpype_params_ac`, `acpype_params_cns`, `acpype_params_gmx`, `acpype_params_gmx_opls` and `acpype_convert_amber_to_gmx`: new properties for the acpype options (`charge_method`, `multiplicity`, `atom_type`, `protein_ff`, `qprog`, `keyword`, `max_time`, `predindex`, `gmx4`, `merge`, `sorted`, `cnstop`, `chiral`, `split_molecules`, `direct`), set to the acpype defaults so that the provenance records the values used.
* [FIX] `acpype_params_gmx`, `acpype_params_gmx_opls` and `acpype_convert_amber_to_gmx`: the molecule name of the `[ moleculetype ]` and `[ molecules ]` sections of the itp and top outputs keeps the column width written by acpype. acpype runs with the `basename` itself (`-b BBB`) instead of a random name that was replaced afterwards.
* [FIX] `acpype_params_cns`: the inp output loads the top, par and pdb outputs by their names, instead of the `BBB_CNS.top`, `BBB_CNS.par` and `BBB_NEW.pdb` files of acpype.
* [FIX] `acpype_params_ac`, `acpype_params_cns`, `acpype_params_gmx`, `acpype_params_gmx_opls` and `acpype_convert_amber_to_gmx`: an empty `basename` is replaced by `BBB` also where the block looks for the outputs of acpype, which it did not find.
* [FIX] `acpype_params_ac`, `acpype_params_cns`, `acpype_params_gmx` and `acpype_params_gmx_opls`: a `charge` that is not an integer is replaced by 0 with a log, instead of raising a `TypeError`.
* [FIX] `reduce_add_hydrogens`: the `metal_bump` and `non_metal_bump` values are written next to their flags (`-METALBump<value>`, `-NONMETALBump<value>`), the way reduce reads them.
* [CHANGE] `babel_minimize`: a property with a value that is not valid is left out with a log saying that obminimize uses its own default (the log said that a default value was assigned). `criteria`, `rvdw` and `rele` must be numbers: values like `1abc` were accepted. Properties that are not set are no longer logged as not valid.
* [CHANGE] `babel_convert`, `babel_add_hydrogens` and `babel_remove_hydrogens`: no "not compatible" log for `input_format`, `output_format` or `coordinates` when they are not set.
* [FIX] `babel_convert`, `babel_add_hydrogens` and `babel_remove_hydrogens`: `ph` set to None adds no `-p None` to the obabel command.
* [DOCS] `babel_convert`: the `flex` property is documented as it works: when False (the default), only the largest contiguous fragment is kept (strip salts).
* [DOCS] `acpype_params_ac`, `acpype_params_cns`, `acpype_params_gmx` and `acpype_params_gmx_opls`: the `charge` default is None (guessed by acpype). `babel_convert`, `babel_add_hydrogens` and `babel_remove_hydrogens`: the `ph` default is None (the documented 7.4 was not used), and the output formats `dat`, `log`, `xml` and `xtc`, accepted by the blocks, are documented.
* [UPDATE] Python 3.11 to 3.13.

## What's new in version [5.3.2](https://github.com/bioexcel/biobb_chemistry/releases/tag/v5.3.2)?

### Changes

* [FIX] `babel_convert`, `babel_add_hydrogens` and `babel_remove_hydrogens`: remove from a PDBQT output the PDB records of the input (`HEADER`, `COMPND`, `AUTHOR`, `SEQRES`...) that Open Babel >=3.2 copies to it, which AutoDock Vina rejects ("Unknown or inappropriate tag found").

## What's new in version [5.3.1](https://github.com/bioexcel/biobb_chemistry/releases/tag/v5.3.1)?

### Changes

* [FIX] `reduce_add_hydrogens` and `reduce_remove_hydrogens`: add the standalone `reduce` package as a dependency, as AmberTools >=26 no longer ships the `reduce` binary ([#13](https://github.com/bioexcel/biobb_chemistry/issues/13)).
* [FIX] `reduce_remove_hydrogens`: ignore the exit code 255 that `reduce -Trim` always returns when the output file is created.
* [TEST] `acpype_convert_amber_to_gmx`: accept the atom type masses that acpype >=2026.9.2 writes in the `[ atomtypes ]` section.
* [CI] Run the tests on GitHub-hosted runners and pin the container tests to Ubuntu 24.04.

## What's new in version [5.3.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v5.3.0)?

### Changes

* [UPDATE] Update to biobb_common 5.3.1

## What's new in version [5.2.1](https://github.com/bioexcel/biobb_amber/releases/tag/v5.2.1)?

### Changes

* [UPDATE] Update to biobb_common 5.2.2

## What's new in version [5.2.0](https://github.com/bioexcel/biobb_amber/releases/tag/v5.2.0)?

### Changes

* [UPDATE] Update to biobb_common 5.2.0

## What's new in version [5.1.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v5.1.0)?

### Changes

* [UPDATE](general): Update to biobb_common 5.1.0

## What's new in version [5.0.3](https://github.com/bioexcel/biobb_chemistry/releases/tag/v5.0.3)?

### Changes

* [FIX](all): Accept lists in different formats on input properties.

## What's new in version [5.0.2](https://github.com/bioexcel/biobb_chemistry/releases/tag/v5.0.2)?

### Changes
* [FEATURE](all): AcpypeConvertAMBERtoGMX module


## What's new in version [5.0.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v5.0.0)?

### Changes

* [FEATURE](__init__): Importing submodules when a module is loaded

## What's new in version [4.2.1](https://github.com/bioexcel/biobb_chemistry/releases/tag/v4.2.1)?
In version 4.2.1 some improvements have been introduced in the babel tools.

### New features

* New properties in BabelAddHydrogens (babel)
* New properties in BabelConvert (babel)
* New properties in BabelRemoveHydrogens (babel)

## What's new in version [4.2.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v4.2.0)?
In version 4.2.0 the dependency biobb_common has been updated to 4.2.0 version.

### New features

* Update to biobb_common 4.2.0 (general)
* Minor bug fixes in BabelAddHydrogens (babel)

## What's new in version [4.1.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v4.1.0)?
In version 4.1.0 the dependency biobb_common has been updated to 4.1.0 version.

### New features

* Update to biobb_common 4.1.0 (general)

## What's new in version [4.0.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v4.0.0)?
In version 4.0.0 the dependency biobb_common has been updated to 4.0.0 version.

### New features

* Update to biobb_common 4.0.0 (general)

## What's new in version [3.9.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v3.9.0)?
In version 3.9.0 the dependency biobb_common has been updated to 3.9.0 version.

### New features

* Update to biobb_common 3.9.0 (general)
* All inputs/outputs are checked for correct file format, extension and type (general)

## What's new in version [3.8.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v3.8.0)?
In version 3.8.0 the dependency biobb_common has been updated to 3.8.1 version.

### New features

* Update to biobb_common 3.8.1 (general)

## What's new in version [3.7.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v3.7.0)?
In version 3.7.0 the dependency biobb_common has been updated to 3.7.0 version.

### New features

* Update to biobb_common 3.7.0 (general)

## What's new in version [3.6.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v3.6.0)?
In version 3.6.0 the dependency biobb_common has been updated to 3.6.0 version.

### New features

* Update to biobb_common 3.6.0 (general)

## What's new in version [3.5.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v3.5.0)?
In version 3.5.0 the dependency biobb_common has been updated to 3.5.1 version. Also, there has been implemented the new version of docstrings, therefore the JSON Schemas have been modified.

### New features

* Update to biobb_common 3.5.1 (general)
* New extended and improved JSON schemas (Galaxy and CWL-compliant) (general)

### Other changes

* New docstrings

## What's new in version [3.0.2](https://github.com/bioexcel/biobb_chemistry/releases/tag/v3.0.2)?
In version 3.0.2 the dependency biobb_common has been updated to 3.0.1 version.

### New features

* Update to biobb_common 3.0.1

## What's new in version [3.0.1](https://github.com/bioexcel/biobb_chemistry/releases/tag/v3.0.1)?
In version 3.0.1 Ambertools has been updated from 19.10 to 20.0. Openbabel has been downgraded and fixed to 2.4.1. A new conda installation recipe has been introduced.

### New features

* Update to Ambertools 20.0 (ambertools module)
* Fixed to Openbabel 2.4.1 (babelm module)

### Bug fixes

* Fixed bugs in unittests for .itp, .lib and .prmtop files (unittests)

## What's new in version [3.0.0](https://github.com/bioexcel/biobb_chemistry/releases/tag/v3.0.0)?
In version 3.0.0 Python has been updated to version 3.7. Big changes in the documentation style and content. Finally a new conda installation recipe has been introduced.

### New features

* Update to Python 3.7 (general)
* New conda installer (installation)
* Adding type hinting for easier usage (API)
* Deprecating os.path in favour of pathlib.path (modules)
* New command line documentation (documentation)

### Other changes

* New documentation styles (documentation)