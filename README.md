# Hyper's useless AI Agent

## About

This was another project for boot.dev.

This is a very basic AI agent using Gemini flash 2.5.
Took me a while to complete, mostly because I was wrapped up with other stuff, but I'm glad I made the time in the end.

## Usage

After cloning the repo, you will need to have a file called ".env" at the root of the project, that has a single line
storing a global variable called "GEMINI_API_KEY", storing your actual API key as a string in order to use this agent.

This project includes a sample working directory to work with. In order to change it, go into "config.py", and change
the "WORKING_DIR" string to any path you might want to use. Just be absolutely careful.

Running the agent:

```sh
uv run main.py "[prompt goes here]" --verbose
```

## Thanks

As always, huge thanks to [boot.dev](https://boot.dev), for putting this guided project together, could not have done
this in a reasonable amount of time without their efforts. Go show them some love too!
