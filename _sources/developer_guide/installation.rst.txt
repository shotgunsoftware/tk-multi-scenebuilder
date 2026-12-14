Installation
============

Requirements
------------

The Scene Builder requires:

- Toolkit Core v0.19.1 or later and Python 3.9 or later.
- **tk-framework-shotgunutils** v5.x.x, v5.2.1 or later.
- **tk-framework-qtwidgets** v2.x.x, v2.11.0 or later.
- **tk-multi-loader2**, configured in the same environment. The Scene Builder
  loads files with the Loader actions named in its presets, so files are loaded
  exactly as if the artist used the Loader.
- **tk-multi-breakdown2**, configured in the same environment. The Scene
  Builder uses the Scene Breakdown to find the published files already loaded
  in the scene, and to update the out of date ones.

.. note:: The Scene Breakdown matches the files loaded in the scene with
    published files by path. Published files must be stored under a storage
    root of the configuration, otherwise the Scene Builder cannot tell which
    files are already loaded or out of date, and lists every file as
    **Ready to Build**.

Adding the App to a Configuration
---------------------------------

Add a location for the app, replacing ``vX.Y.Z`` with the version to use:

.. code-block:: yaml

    apps.tk-multi-scenebuilder.location:
      type: app_store
      name: tk-multi-scenebuilder
      version: vX.Y.Z

Then add the app to the engine of each environment where artists build their
scenes, usually the asset step and shot step environments, next to the Loader
and the Scene Breakdown. Adding it to the menu favorites makes it easier to
find. For example, in Maya:

.. code-block:: yaml

    settings.tk-maya.shot_step:
      apps:
        tk-multi-breakdown2: "@settings.tk-multi-breakdown2.maya"
        tk-multi-loader2: "@settings.tk-multi-loader2.maya"
        tk-multi-scenebuilder: "@settings.tk-multi-scenebuilder.maya.shot"
      menu_favourites:
      - {app_instance: tk-multi-scenebuilder, name: Scene Builder...}

The app registers a **Scene Builder...** command in the engine menu. Its
settings are described in :doc:`configuration`.
