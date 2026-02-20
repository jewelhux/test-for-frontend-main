class BaseError(Exception):
    def __init__(self, *args, **kwargs):
        if args:
            self.message = args[0]
        else:
            self.message = None

        super().__init__(*args, **kwargs)
