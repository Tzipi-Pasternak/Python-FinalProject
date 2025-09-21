import os
import click
import repository


@click.command()
@click.argument('name')
@click.argument('parameter', required=False, nargs=-1)
def CLI(name, parameter=None):
    name = ' '.join(name.split())
    repository.path = os.getcwd()
    click.echo(f"Current working directory: {repository.path}")

    if name == 'init':
        repository.wit_init()
    elif name == 'add':
        for file_name in parameter:
            repository.wit_add(file_name)
    elif name == 'commit':
        repository.wit_commit(' '.join(parameter))
    elif name == 'log':
        click.echo("Entered log function")
        repository.wit_log()
    elif name == 'status':
        repository.wit_status()
    elif name == 'checkOut':
        repository.wit_checkOut(' '.join(parameter))
    else:
        click.echo(f"Unknown command: {name}")


if __name__ == "__main__":
    CLI()
