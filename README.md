# UnlimitedBD TrueNAS MCP

Created and owned by Shoukhin.

Serve read-only TrueNAS middleware system-version and storage pool health summaries through a local MCP server.

## Install and use

Create a new Python virtual environment and install the pinned SDK using `python -m pip install -r requirements.txt`. Test the synthetic fixture first. The program speaks MCP over stdio, not HTTP.

```sh
python server.py --fixture example-fixture.json
python -m unittest -v
```

For an authorized real deployment, replace the fixture option with --midclt with the trusted local executable path. Do not put secrets in command-line arguments, source code or repository files. Configure only a least-privilege read-only account and trust the client that launches the server. No redirect following or remote listener is implemented.

## Tools

- `read_truenas_version`: Read the local TrueNAS version. No arguments.
- `summarize_pool_health`: Count pools by declared health and status. No arguments.

## AI integration

Input: Operator-selected trusted local midclt executable, or synthetic middleware response fixture. No tool accepts middleware method names, commands, paths or credentials.

Output: TrueNAS version and aggregated pool status and healthy/unhealthy/unknown counts, without pool names, GUIDs, disk serials or mount paths.

Limitations: Uses fixed midclt call system.info and pool.query only, as an already authorized local OS account. No sudo, configuration changes, storage commands, remote SSH or arbitrary middleware methods. Requires locally permitted middleware read access. Windows and generic Linux use synthetic fixtures for testing; live operation targets TrueNAS only.

Core tests include synthetic fixtures and fixed-method/endpoint policy. Full MCP protocol tests require the pinned SDK. Read-only annotations are advisory. No live production deployment or hosted ChatGPT/Claude connection has been provisioned. Do not publish local diagnostics or access secrets.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Mcp #Truenas #Zfs #Nas #StorageMonitoring #Middleware #Python #UnlimitedbdLabs #Automation #OpenSource

## License

MIT. See LICENSE. The SDK and its dependencies retain their licenses.
