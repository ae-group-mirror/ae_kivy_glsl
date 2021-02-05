""" unit tests """
from tests.conftest import skip_gitlab_ci

from kivy.uix.boxlayout import BoxLayout

from ae.kivy_glsl import ShadersMixin


def test_declaration():
    assert ShadersMixin


class ShaderBoxLayout(ShadersMixin, BoxLayout):
    """ test class """


@skip_gitlab_ci
class TestShadersMixin:
    def test_add_renderer(self):
        sbl = ShaderBoxLayout()
        rix = sbl.add_renderer()
        assert rix >= 0
        assert sbl.renderers
