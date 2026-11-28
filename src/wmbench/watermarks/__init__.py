"""Watermarking methods.

Every method module defines:
    embed(audio, key, ...)  -> watermarked audio
    detect(audio, key)      -> detection score
    THRESHOLD               -> scores above this count as detected
"""
