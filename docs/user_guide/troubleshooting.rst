Troubleshooting
===============

The Scene Builder Is Not in the Menu
------------------------------------

The Scene Builder is only available where your pipeline team has set it up,
usually when you work on an asset or shot task. Make sure you opened a work
file on a task. If the command is still missing, contact your pipeline team.

The List Is Empty
-----------------

- **Check your task.** The files listed depend on the task you are working on.
  Some presets need a task, and steps that do not pull files from other steps
  show nothing.
- **Check the assets of your shot.** To list the work of the assets in your
  shot, the assets must be added to the shot's **Assets** field in Flow
  Production Tracking.
- **Check the task dependencies.** Presets that list the work of earlier tasks
  of the same asset or shot rely on the task dependencies set in Flow
  Production Tracking.
- **Check what was published.** Only published files of the types used by the
  preset are listed.

.. image:: ../resources/shot_assets_field.png
    :alt: A shot with two assets in its Assets field in Flow Production Tracking

Best Matching Step Only Is Not Available
----------------------------------------

The option is disabled when the step of your task does not pull files from
other steps. Contact your pipeline team if you expect it to.

Built Files Stay in Ready to Build
----------------------------------

If files you already built are still listed under **Ready to Build**, the
Scene Builder cannot match them with the files in your scene, and building
again would load them a second time. Contact your pipeline team.

The Window Is Empty
-------------------

The Scene Builder needs the Loader and the Scene Breakdown to be set up for the
same task. If one of them is missing, the window stays empty and an error is
logged. Contact your pipeline team.
