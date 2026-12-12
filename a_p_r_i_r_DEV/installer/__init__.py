r"""The release's installer: the receiver of installs and copies, and the release's own check (the integrated design,
S7). It lies in DEV in this folder, with its two start programs in start\; DEV's Make_Release.bat ships it in every
release, the start programs at the release's top. It runs from an unpacked release, on the PC's own Python, with the
standard library and the release's own copy of the project's code; never inside the tree it changes.
"""
