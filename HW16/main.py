from console_ui import ConsoleDbApp
from HW16.raw_provider import RawSQLProvider
from HW16.orm_provider import ORMProvider


def main():
    app = ConsoleDbApp(RawSQLProvider, ORMProvider)
    app.start_app()


if __name__ == "__main__":
    main()
