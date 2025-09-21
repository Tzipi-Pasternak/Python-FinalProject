import os
import click
import repository


@click.command()
@click.argument('name')
@click.argument('parameter', required=False, nargs=-1)
def CLI(name, parameter=None):
    repository.path = os.getcwd()

    if name == 'init':
        repository.wit_init()
    elif name == 'add':
        for file_name in parameter:
            repository.wit_add(file_name)
    elif name == 'commit':
        repository.wit_commit(' '.join(parameter))
    elif name == 'log':
        repository.wit_log()
    elif name == 'status':
        repository.wit_status()
    elif name == 'checkOut':
        repository.wit_checkOut(' '.join(parameter))
    elif name == 'push':
        repository.wit_push()
    else:
        click.echo(f"Unknown command: {name}")


if __name__ == "__main__":
    CLI()
