from unittest.mock import call

import pytest

from src.bank_account import BankAccount
from src.logger import Logger
from src.transaction import Transaction


@pytest.mark.integration
def test_deposit_updates_balance_and_logs_message(mocker):
    logger = Logger()
    log_spy = mocker.spy(logger, "log")
    account = BankAccount(logger, balance=100)

    account.deposit(50)

    assert account.balance == 150
    log_spy.assert_called_once_with("deposit: 50 kr, saldo 150 kr")


@pytest.mark.integration
def test_withdraw_updates_balance_and_logs_message(mocker):
    logger = Logger()
    log_spy = mocker.spy(logger, "log")
    account = BankAccount(logger, balance=200)

    result = account.withdraw(50)

    assert result is True
    assert account.balance == 150
    log_spy.assert_called_once_with("withdraw: 50 kr, saldo 150 kr")


@pytest.mark.integration
def test_withdraw_without_enough_balance_keeps_balance_and_logs_failure(mocker):
    logger = Logger()
    log_spy = mocker.spy(logger, "log")
    account = BankAccount(logger, balance=100)

    result = account.withdraw(200)

    assert result is False
    assert account.balance == 100
    log_spy.assert_called_once_with(
        "withdraw: kunde inte ta ut 200 kr från kontot"
    )


@pytest.mark.integration
def test_successful_transfer_updates_both_accounts_and_logs_messages(mocker):
    logger = Logger()
    log_spy = mocker.spy(logger, "log")
    from_account = BankAccount(logger, balance=1000)
    to_account = BankAccount(logger, balance=200)
    transaction = Transaction()

    transaction.transfer(300, from_account, to_account)

    assert from_account.balance == 700
    assert to_account.balance == 500
    assert log_spy.call_args_list == [
        call("withdraw: 300 kr, saldo 700 kr"),
        call("deposit: 300 kr, saldo 500 kr"),
    ]


@pytest.mark.integration
def test_failed_transfer_keeps_balances_and_only_logs_failed_withdrawal(mocker):
    logger = Logger()
    log_spy = mocker.spy(logger, "log")
    from_account = BankAccount(logger, balance=100)
    to_account = BankAccount(logger, balance=200)
    transaction = Transaction()

    transaction.transfer(300, from_account, to_account)

    assert from_account.balance == 100
    assert to_account.balance == 200
    log_spy.assert_called_once_with(
        "withdraw: kunde inte ta ut 300 kr från kontot"
    )
