import functools
import datetime


def log(filename=None):
    """
    Декоратор для логирования выполнения функции.

    :param filename: имя файла для записи логов.
                     Если None — логирование в консоль.
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start_time = datetime.datetime.now()
            log_message_start = (
                f"[{start_time}] START: {func.__name__} "
                f"args={args}, kwargs={kwargs}"
            )

            try:
                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(log_message_start + "\n")
                else:
                    print(log_message_start)

                result = func(*args, **kwargs)

                end_time = datetime.datetime.now()
                log_message_success = (
                    f"[{end_time}] SUCCESS: {func.__name__} "
                    f"result={result}"
                )

                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(log_message_success + "\n")
                else:
                    print(log_message_success)

                return result

            except Exception as e:
                error_time = datetime.datetime.now()
                log_message_error = (
                    f"[{error_time}] ERROR: {func.__name__} "
                    f"exception={type(e).__name__} "
                    f"args={args}, kwargs={kwargs}"
                )

                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(log_message_error + "\n")
                else:
                    print(log_message_error)

                raise  # повторно выбрасываем исключение

        return wrapper

    return decorator