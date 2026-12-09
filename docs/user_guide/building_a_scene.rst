Building a Scene
================

Opening the Scene Builder
-------------------------

Open a work file on a task, then choose **Scene Builder...** from the Flow
Production Tracking menu of your content creation software.

.. image:: ../resources/menu.png
    :alt: The Scene Builder command in the Flow Production Tracking menu of Maya

The Scene Builder lists the files published on the earlier tasks your work
depends on, for example the rig tasks of the assets in your shot. Each file shows its thumbnail, the asset or shot it belongs to, its
task, name, file type and version.

.. image:: ../resources/dialog_overview.png
    :alt: The Scene Builder on a shot Layout task, with files ready to build

.. _scenebuilder-choosing-a-preset:

Choosing a Preset
-----------------

The list at the top of the window holds the presets set up by your
pipeline team, for example one to reference the work of the assets in your
shot, and one for the earlier tasks of the same shot. Choosing another preset
refreshes the list of files.

.. note:: The Scene Builder cannot tell which files were imported into your
    scene. When you open it again, files you imported with an Import preset are
    shown under **Ready to Build** again, and building them imports another copy.
    To avoid duplicates, use a Reference preset, or uncheck the files you already
    imported before you click **Build**.

Understanding the File Groups
-----------------------------

Files are grouped by what the Scene Builder found in your scene:

- **Ready to Build**: the file is not in your scene yet. It is loaded when you
  build.
- **Out of Date**: an older version of the file is in your scene. It is updated
  to the latest version when you build.
- **Loaded**: the latest version is already in your scene. There is nothing to
  do.
- **Invalid Loaded**: the file is in your scene, but it is no longer part of
  the preset, for example because the asset was removed from your shot. Your
  pipeline team decides what happens to these files when you build. By default,
  nothing happens.

Within each group, files are sorted by asset or shot name.

Showing Only the Best Matching Files
------------------------------------

An asset often has work published on several tasks, for example a rig and a
model. Most of the time you only need one of them. When **Best matching step
only** is checked, the Scene Builder only shows the most suitable file for
each asset, for example its rig, or its model when there is no rig yet.

Uncheck **Best matching step only** to see all the files. The extra files are
shown unchecked, so you can choose the ones you also want to build.

.. image:: ../resources/best_matching_step_off.png
    :alt: Best matching step only unchecked, with the extra models listed unchecked

The Scene Builder remembers your choice the next time you open it. The option
is not available when your task does not use the work of other tasks.

Finding Files
-------------

Type in the filter field to only show the files whose asset or shot, task,
name or file type contains that text. **Check All** and **Uncheck All** only
change the files currently shown, which makes it easy to select the files of a
single asset.

The counter next to **Build** shows how many files will be built, including
checked files hidden by the filter.

.. image:: ../resources/filter.png
    :alt: Text typed in the filter field, with the counter next to Build

Building Your Scene
-------------------

Click **Build** to load the checked **Ready to Build** files and update the
checked **Out of Date** files. The files then move to the **Loaded** group.
**Build** is not available when there is nothing to build.

While the files are built, a banner at the top of the window shows how many
files are being built. When the build is done, the banner shows how many files
were built. If a file cannot be built, an error message tells you why, and the
list is refreshed to show what is in your scene.

.. image:: ../resources/statuses.png
    :alt: A file out of date and a file loaded, after building

If something does not look right, see :doc:`troubleshooting`.
