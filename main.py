import click

@click.group()
def cli():
	pass

@cli.command()
@click.argument('dependency')
@click.option('--project', required=True, help='Path to the project')
def add(dependency, project):
	"""Add a dependency to the project"""
	# Implementation goes here
	click.echo(f'Adding {dependency} to {project}')

@cli.command()
@click.argument('dependency')
@click.option('--project', required=True, help='Path to the project')
def remove(dependency, project):
	"""Remove a dependency from the project"""
	# Implementation goes here
	click.echo(f'Removing {dependency} from {project}')

@cli.command()
@click.argument('dependency')
@click.option('--project', required=True, help='Path to the project')
def update(dependency, project):
	"""Update a dependency in the project"""
	# Implementation goes here
	click.echo(f'Updating {dependency} in {project}')

@cli.command()
@click.option('--project', required=True, help='Path to the project')
def check(project):
	"""Check for dependency conflicts in the project"""
	# Implementation goes here
	click.echo(f'Checking for conflicts in {project}')

if __name__ == '__main__':
	cli()
