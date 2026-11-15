photon_platform.formulator.formulator
=====================================

.. py:module:: photon_platform.formulator.formulator

.. autoapi-nested-parse::

   Formulator: A dynamic form builder in Python using Textual and YAML.

   Formulator uses a YAML blueprint to generate an interactive form in the
   terminal using the Textual library. This script dynamically creates form
   fields and buttons based on the provided blueprint and performs validation
   checks on the input values when the form is submitted. Users can easily add new
   validation rules by adding new validation methods to the 'Validator' class.



Classes
-------

.. autoapisummary::

   photon_platform.formulator.formulator.Formulator


Functions
---------

.. autoapisummary::

   photon_platform.formulator.formulator.load_blueprint


Module Contents
---------------

.. py:function:: load_blueprint(filename)

.. py:class:: Formulator(form_blueprint, validator=None, composer=None)

   Bases: :py:obj:`textual.app.App`


   Formulator class that extends the App class from the Textual library.

   This class represents the application for creating a dynamic form from a
   YAML blueprint. It also includes methods for handling events such as button
   presses and saving form data.


   .. py:attribute:: CSS_PATH
      :value: 'formulator.css'



   .. py:attribute:: TITLE
      :value: 'FORMULATOR'



   .. py:attribute:: BINDINGS
      :value: [('ctrl+s', 'save', 'save'), ('ctrl+p', 'screenshot', 'screenshot'), ('ctrl+q', 'quit', 'quit')]



   .. py:attribute:: form_blueprint


   .. py:attribute:: title


   .. py:attribute:: validator


   .. py:attribute:: composer


   .. py:method:: compose() -> textual.app.ComposeResult


   .. py:method:: on_button_pressed(event: textual.widgets.Button.Pressed) -> None

      Event handler called when a button is pressed.

      If the 'Save' button is pressed, it calls the action_save method to validate
      and save the form data. If the 'Quit' button is pressed, it exits the application.



   .. py:method:: action_save()

      Method called when the 'Save' button is pressed.

      This method retrieves and validates the data from the form fields, then
      either displays validation errors or returns the form data and exits the
      application.



   .. py:method:: action_screenshot(path: str = './') -> None

      Save an SVG "screenshot". This action will save an SVG file containing
      the current contents of the screen.

      :param filename: Filename of screenshot, or None to auto-generate. Defaults to None.
      :type filename: str | None, optional
      :param path: Path to directory. Defaults to "./".
      :type path: str, optional



