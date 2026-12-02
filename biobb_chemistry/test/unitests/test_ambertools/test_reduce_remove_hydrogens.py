# type: ignore
from biobb_common.tools import test_fixtures as fx
from biobb_chemistry.ambertools.reduce_remove_hydrogens import reduce_remove_hydrogens


class TestReduceRemoveHydrogens():
    def setup_class(self):
        fx.test_setup(self, 'reduce_remove_hydrogens')

    def teardown_class(self):
        fx.test_teardown(self)
        pass

    def test_remove_hydrogens(self):
        returncode = reduce_remove_hydrogens(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_path'])
        assert fx.exe_success(returncode)
        # assert fx.equal(self.paths['output_path'], self.paths['ref_output_reduce_path'])

    def test_remove_hydrogens_raise_error(self):
        # reduce -Trim exits with 255 on success: raise_error must not turn that into an error
        properties = {**self.properties, 'raise_error': True}
        returncode = reduce_remove_hydrogens(properties=properties, **self.paths)
        assert fx.not_empty(self.paths['output_path'])
        assert fx.exe_success(returncode)
