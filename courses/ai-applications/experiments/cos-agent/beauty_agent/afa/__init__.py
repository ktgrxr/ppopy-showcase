"""Neutralized AFA policy package.

Real AFA v5 question priority, scoring formulas, termination rules, and
v67 RL training/evaluation datasets are excluded from this public showcase.
"""
from .stub_policy import StubAFAPolicy, AFAStepStub

__all__ = ["StubAFAPolicy", "AFAStepStub"]
