from __future__ import annotations
from typing import Any, Optional

class _Namespace:
    __slots__ = ('_c',)

    def __init__(self, client):
        self._c = client


class _Address(_Namespace):

    async def add_address(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Address/addAddress', json=json, params=params, **kw)
    async def delete_address(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Address/deleteAddress', json=json, params=params, **kw)
    async def get_address_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Address/getAddressList', json=json, params=params, **kw)
    async def get_city_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Address/getCityList', json=json, params=params, **kw)
    async def get_default_address(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Address/getDefaultAddress', json=json, params=params, **kw)
    async def get_state_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Address/getStateList', json=json, params=params, **kw)
    async def set_default_address(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Address/setDefaultAddress', json=json, params=params, **kw)
    async def update_address(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Address/updateAddress', json=json, params=params, **kw)

class _Agreement(_Namespace):

    async def confirm_cheque_agreement(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Agreement/confirmChequeAgreement', json=json, params=params, **kw)
    async def confirm_validation_inquiry_agreement(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Agreement/confirmValidationInquiryAgreement', json=json, params=params, **kw)
    async def get_cheque_agreement(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Agreement/getChequeAgreement', json=json, params=params, **kw)
    async def get_micro_loan_agreement(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Agreement/getMicroLoanAgreement', json=json, params=params, **kw)
    async def get_saving_plan_agreement(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Agreement/getSavingPlanAgreement', json=json, params=params, **kw)
    async def get_validation_inquiry_agreement(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/agreement/getValidationInquiryAgreement', json=json, params=params, **kw)

class _Billing(_Namespace):

    async def account_bill_report_request_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Billing/accountBillReportRequestInquiry', json=json, params=params, **kw)
    async def get_account_bill_with_aggregations(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Billing/getAccountBillWithAggregations', json=json, params=params, **kw)
    async def get_account_bill_with_sign(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Billing/getAccountBillWithSign', json=json, params=params, **kw)
    async def get_credit_invoice_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Billing/getCreditInvoiceList', json=json, params=params, **kw)
    async def get_cyber_gift_cards_invoice_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Billing/getCyberGiftCardsInvoiceList', json=json, params=params, **kw)
    async def get_gift_cards_invoice_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Billing/getGiftCardsInvoiceList', json=json, params=params, **kw)
    async def get_pay_bills(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Billing/getPayBills', json=json, params=params, **kw)
    async def list_settlements(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Billing/listSettlements', json=json, params=params, **kw)
    async def register_account_bill_report_request(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Billing/registerAccountBillReportRequest', json=json, params=params, **kw)

class _Cheque(_Namespace):

    async def cheque_carriers_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Cheque/chequeCarriersInquiry', json=json, params=params, **kw)
    async def cheque_service_accessiblity_check(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Cheque/chequeServiceAccessiblityCheck', json=json, params=params, **kw)
    async def cheque_status_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Cheque/chequeStatusInquiry', json=json, params=params, **kw)
    async def cheque_transfer_preview(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Cheque/chequeTransferPreview', json=json, params=params, **kw)
    async def cheque_transfer_request(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Cheque/chequeTransferRequest', json=json, params=params, **kw)
    async def get_cheque_transfer_requests(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Cheque/getChequeTransferRequests', json=json, params=params, **kw)
    async def transfer_cheque(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Cheque/transferCheque', json=json, params=params, **kw)

class _ClubClub(_Namespace):

    async def buy_chips(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v1/club/buyChips', json=json, params=params, **kw)
    async def chips_generated_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/club/chipsGeneratedInquiry', json=json, params=params, **kw)
    async def get_club_campaign_by_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/club/getClubCampaignByStatus', json=json, params=params, **kw)
    async def get_club_campaign_details(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/club/getClubCampaignDetails', json=json, params=params, **kw)
    async def get_my_club_chips(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/club/getMyClubChips', json=json, params=params, **kw)
    async def get_score_account(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/club/getScoreAccount', json=json, params=params, **kw)
    async def get_score_history(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/club/getScoreHistory', json=json, params=params, **kw)
    async def get_user_club_campaigns(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/club/getUserClubCampaigns', json=json, params=params, **kw)

class _ClubDiscountCode(_Namespace):

    async def get_categories(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/discountCode/getCategories', json=json, params=params, **kw)
    async def get_category_detail(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/discountCode/getCategoryDetail', json=json, params=params, **kw)
    async def get_tags(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/discountCode/getTags', json=json, params=params, **kw)
    async def get_user_discount_codes(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/discountCode/getUserDiscountCodes', json=json, params=params, **kw)
    async def purchase(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v1/discountCode/purchase', json=json, params=params, **kw)

class _ClubFaq(_Namespace):

    async def get_subject_detail(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/faq/getSubjectDetail', json=json, params=params, **kw)
    async def get_subjects(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/faq/getSubjects', json=json, params=params, **kw)

class _ClubGiftCode(_Namespace):

    async def submit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v1/giftCode/submit', json=json, params=params, **kw)

class _ClubRating(_Namespace):

    async def get_rating(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/rating/getRating', json=json, params=params, **kw)
    async def submit_rating(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v1/rating/submitRating', json=json, params=params, **kw)

class _ClubReferral(_Namespace):

    async def can_submit_referral_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/referral/canSubmitReferralCode', json=json, params=params, **kw)
    async def cancel_referral_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v1/referral/cancelReferralCode', json=json, params=params, **kw)
    async def get_or_generate_referral_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v1/referral/getOrGenerateReferralCode', json=json, params=params, **kw)
    async def submit_referral_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v1/referral/submitReferralCode', json=json, params=params, **kw)

class _ClubRewardCampaign(_Namespace):

    async def get_all(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/rewardCampaign/getAll', json=json, params=params, **kw)
    async def get_coefficient_reward_campaign_details(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/rewardCampaign/getCoefficientRewardCampaignDetails', json=json, params=params, **kw)
    async def get_package_reward_campaign_details(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/rewardCampaign/getPackageRewardCampaignDetails', json=json, params=params, **kw)
    async def join(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v1/rewardCampaign/join', json=json, params=params, **kw)

class _ClubTicketing(_Namespace):

    async def get_overall_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/ticketing/getOverallStatus', json=json, params=params, **kw)
    async def get_subject_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/ticketing/getSubjectInfo', json=json, params=params, **kw)
    async def get_subjects(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v1/ticketing/getSubjects', json=json, params=params, **kw)
    async def get_attachment_hashes(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v2/ticketing/getAttachmentHashes', json=json, params=params, **kw)
    async def get_user_ticket_details(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v2/ticketing/getUserTicketDetails', json=json, params=params, **kw)
    async def get_user_tickets(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/marketing/api/v2/ticketing/getUserTickets', json=json, params=params, **kw)
    async def add_note(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v3/ticketing/addNote', json=json, params=params, **kw)
    async def create(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/marketing/api/v3/ticketing/create', json=json, params=params, **kw)

class _Configuration(_Namespace):

    async def get_banks_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Configuration/getBanksInfo', json=json, params=params, **kw)
    async def get_client_version(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Configuration/getClientVersion', json=json, params=params, **kw)
    async def get_re_print_card_request_causes(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Configuration/getRePrintCardRequestCauses', json=json, params=params, **kw)
    async def get_secondary_card_request_causes(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Configuration/getSecondaryCardRequestCauses', json=json, params=params, **kw)
    async def get_transfer_purpose(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Configuration/getTransferPurpose', json=json, params=params, **kw)

class _Contact(_Namespace):

    async def get_contacts(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Contact/getContacts', json=json, params=params, **kw)

class _CyberCard(_Namespace):

    async def activate_cyber_gift_card_by_user(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/CyberCard/activateCyberGiftCardByUser', json=json, params=params, **kw)
    async def create_cyber_gift_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/CyberCard/createCyberGiftCard', json=json, params=params, **kw)
    async def get_cyber_gift_card_balance(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/CyberCard/getCyberGiftCardBalance', json=json, params=params, **kw)
    async def get_cyber_gift_cards(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/CyberCard/getCyberGiftCards', json=json, params=params, **kw)
    async def get_received_cyber_gift_cards(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/CyberCard/getReceivedCyberGiftCards', json=json, params=params, **kw)
    async def share_cyber_card_by_sms(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/CyberCard/shareCyberCardBySms', json=json, params=params, **kw)

class _DebitCard(_Namespace):

    async def add_destination_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DebitCard/addDestinationCard', json=json, params=params, **kw)
    async def edit_destination_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DebitCard/editDestinationCard', json=json, params=params, **kw)
    async def card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/DebitCard/getCardInfo/{card}', json=json, params=params, **kw)
    async def get_cards(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/DebitCard/getCards', json=json, params=params, **kw)
    async def id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('DELETE', '/api/DebitCard/removeDestinationCard/{id}', json=json, params=params, **kw)

class _Deposit(_Namespace):

    async def customer_deposit_satna_transfer(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Deposit/CustomerDepositSatnaTransfer', json=json, params=params, **kw)
    async def add_deposit_number(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Deposit/addDepositNumber', json=json, params=params, **kw)
    async def customer_deposit_paya_transaction_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Deposit/customerDepositPayaTransactionInquiry', json=json, params=params, **kw)
    async def customer_deposit_paya_transfer(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Deposit/customerDepositPayaTransfer', json=json, params=params, **kw)
    async def customer_deposit_pol_transaction_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Deposit/customerDepositPolTransactionInquiry', json=json, params=params, **kw)
    async def customer_deposit_pol_transfer(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Deposit/customerDepositPolTransfer', json=json, params=params, **kw)
    async def customer_deposit_satna_transaction_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Deposit/customerDepositSatnaTransactionInquiry', json=json, params=params, **kw)
    async def delete_deposit_number(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Deposit/deleteDepositNumber', json=json, params=params, **kw)
    async def get_account_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Deposit/getAccountList', json=json, params=params, **kw)
    async def get_customer_aggregated_accounts(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Deposit/getCustomerAggregatedAccounts', json=json, params=params, **kw)
    async def get_customer_deposit_transactions(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Deposit/getCustomerDepositTransactions', json=json, params=params, **kw)
    async def get_customer_deposits(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Deposit/getCustomerDeposits', json=json, params=params, **kw)
    async def get_deposits(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Deposit/getDeposits', json=json, params=params, **kw)
    async def get_user_deposit_numbers(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Deposit/getUserDepositNumbers', json=json, params=params, **kw)
    async def update_deposit_number(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Deposit/updateDepositNumber', json=json, params=params, **kw)

class _DigitalCard(_Namespace):

    async def block_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/blockCard', json=json, params=params, **kw)
    async def change_digital_card_pin(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/changeDigitalCardPin', json=json, params=params, **kw)
    async def change_physical_card_pin(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/changePhysicalCardPin', json=json, params=params, **kw)
    async def get_digital_card_otp_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/getDigitalCardOtpCode', json=json, params=params, **kw)
    async def get_physical_card_otp_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/getPhysicalCardOtpCode', json=json, params=params, **kw)
    async def get_re_print_card_issuance_cost(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/DigitalCard/getRePrintCardIssuanceCost', json=json, params=params, **kw)
    async def get_secondary_card_issuance_cost(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/DigitalCard/getSecondaryCardIssuanceCost', json=json, params=params, **kw)
    async def request_card_renewal(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/requestCardRenewal', json=json, params=params, **kw)
    async def request_digital_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/requestDigitalCard', json=json, params=params, **kw)
    async def request_physical_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/requestPhysicalCard', json=json, params=params, **kw)
    async def request_secondary_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/requestSecondaryCard', json=json, params=params, **kw)
    async def reset_digital_card_pin(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/resetDigitalCardPin', json=json, params=params, **kw)
    async def reset_physical_card_pin(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/resetPhysicalCardPin', json=json, params=params, **kw)
    async def verify_delivery_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/verifyDeliveryCode', json=json, params=params, **kw)
    async def verify_digital_card_otp_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/verifyDigitalCardOtpCode', json=json, params=params, **kw)
    async def verify_physical_card_otp_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DigitalCard/verifyPhysicalCardOtpCode', json=json, params=params, **kw)

class _DirectDebit(_Namespace):

    async def get_direct_debit_options(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/DirectDebit/getDirectDebitOptions', json=json, params=params, **kw)
    async def revoke_direct_debit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/DirectDebit/revokeDirectDebit', json=json, params=params, **kw)

class _GiftCard(_Namespace):

    async def activate_gift_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/GiftCard/activateGiftCard', json=json, params=params, **kw)
    async def create_gift_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/GiftCard/createGiftCard', json=json, params=params, **kw)
    async def get_gift_card_categories(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/GiftCard/getGiftCardCategories', json=json, params=params, **kw)
    async def category_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/GiftCard/getGiftCardCategory/{categoryId}', json=json, params=params, **kw)
    async def get_gift_types_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/GiftCard/getGiftTypesList', json=json, params=params, **kw)
    async def gift_type_status_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/GiftCard/giftTypeStatusInquiry', json=json, params=params, **kw)

class _InAppMessaging(_Namespace):

    async def get_user_campaigns(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/InAppMessaging/getUserCampaigns', json=json, params=params, **kw)

class _Landing(_Namespace):

    async def get_user_auto_card_request_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Landing/getUserAutoCardRequestStatus', json=json, params=params, **kw)
    async def get_user_init_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Landing/getUserInitInfo', json=json, params=params, **kw)
    async def initial_flow_state_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Landing/initialFlowStateInquiry', json=json, params=params, **kw)
    async def process_initial_flow_state(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Landing/processInitialFlowState', json=json, params=params, **kw)
    async def set_user_auto_card_request_choice(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Landing/setUserAutoCardRequestChoice', json=json, params=params, **kw)

class _Loan(_Namespace):

    async def apply_contract(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/applyContract', json=json, params=params, **kw)
    async def assurance_gateway(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/assuranceGateway', json=json, params=params, **kw)
    async def basic_check_usage_credit_validation(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/basicCheckUsageCreditValidation', json=json, params=params, **kw)
    async def calculate_moravedeh_credit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/calculateMoravedehCredit', json=json, params=params, **kw)
    async def cancel_assuranced_loan(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/cancelAssurancedLoan', json=json, params=params, **kw)
    async def check_usage_credit_validation(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/checkUsageCreditValidation', json=json, params=params, **kw)
    async def confirm_digital_commission_expire(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/confirmDigitalCommissionExpire', json=json, params=params, **kw)
    async def confirmed_assurance_expired_bottom_sheet(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/confirmedAssuranceExpiredBottomSheet', json=json, params=params, **kw)
    async def extend_contract_due_date(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/extendContractDueDate', json=json, params=params, **kw)
    async def extend_payment(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/extendPayment', json=json, params=params, **kw)
    async def get_assurance_info_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getAssuranceInfoList', json=json, params=params, **kw)
    async def get_assurance_landing_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getAssuranceLandingInfo', json=json, params=params, **kw)
    async def get_cheque_assurance_catalog(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getChequeAssuranceCatalog', json=json, params=params, **kw)
    async def get_cheque_assurance_steps_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getChequeAssuranceStepsInfo', json=json, params=params, **kw)
    async def get_contract_detail_event_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getContractDetailEventInfo', json=json, params=params, **kw)
    async def get_contract_detail_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getContractDetailInfo', json=json, params=params, **kw)
    async def get_contract_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getContractInfo', json=json, params=params, **kw)
    async def get_contract_landing_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getContractLandingInfo', json=json, params=params, **kw)
    async def get_contracts(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getContracts', json=json, params=params, **kw)
    async def get_credit_card_contract_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getCreditCardContractInfo', json=json, params=params, **kw)
    async def get_extend_payment_invoice(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getExtendPaymentInvoice', json=json, params=params, **kw)
    async def get_income_received_contract_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getIncomeReceivedContractInfo', json=json, params=params, **kw)
    async def get_installments(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getInstallments', json=json, params=params, **kw)
    async def get_installments_detail(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getInstallmentsDetail', json=json, params=params, **kw)
    async def get_loan_contract_agreement_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getLoanContractAgreementList', json=json, params=params, **kw)
    async def get_loan_financial_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getLoanFinancialInfo', json=json, params=params, **kw)
    async def get_loan_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getLoanList', json=json, params=params, **kw)
    async def get_loan_payable_amount(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getLoanPayableAmount', json=json, params=params, **kw)
    async def get_partial_pay_installment_invoice(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getPartialPayInstallmentInvoice', json=json, params=params, **kw)
    async def get_suggested_contracts(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/getSuggestedContracts', json=json, params=params, **kw)
    async def get_usage_credit_timeline(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/getUsageCreditTimeline', json=json, params=params, **kw)
    async def partial_pay_installment(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/partialPayInstallment', json=json, params=params, **kw)
    async def pay_installment(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/payInstallment', json=json, params=params, **kw)
    async def pay_invoice_by_contract_no(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/payInvoiceByContractNo', json=json, params=params, **kw)
    async def pay_loan_pre_settlement(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/payLoanPreSettlement', json=json, params=params, **kw)
    async def plan_based_calculator(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/planBasedCalculator', json=json, params=params, **kw)
    async def remove_user_from_contract(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/removeUserFromContract', json=json, params=params, **kw)
    async def request_next_contract(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/requestNextContract', json=json, params=params, **kw)
    async def revoke_loan(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/revokeLoan', json=json, params=params, **kw)

class _NotificationStatus(_Namespace):

    async def get_sms_notification_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/NotificationStatus/getSmsNotificationStatus', json=json, params=params, **kw)
    async def set_sms_notification_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/NotificationStatus/setSmsNotificationStatus', json=json, params=params, **kw)

class _OauthAuth(_Namespace):

    async def authorize(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/auth/authorize', json=json, params=params, **kw)
    async def validate_username(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/auth/validateUsername', json=json, params=params, **kw)
    async def verify(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/auth/verify', json=json, params=params, **kw)
    async def verify_user_with_image(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/auth/verifyUserWithImage', json=json, params=params, **kw)

class _OauthClaim(_Namespace):

    async def is_user_on_white_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v1/claim/isUserOnWhiteList', json=json, params=params, **kw)

class _OauthDebt(_Namespace):

    async def pay_debt(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/debt/payDebt', json=json, params=params, **kw)

class _OauthDevice(_Namespace):

    async def get_all(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/device/getAll', json=json, params=params, **kw)
    async def logout(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/device/logout', json=json, params=params, **kw)
    async def terminate_all(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/device/terminateAll', json=json, params=params, **kw)

class _OauthFinancialLevel(_Namespace):

    async def get_user_financial_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/financialLevel/getUserFinancialStatus', json=json, params=params, **kw)

class _OauthFingerprint(_Namespace):

    async def disable_biometric(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/fingerprint/disableBiometric', json=json, params=params, **kw)
    async def register_biometric(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/fingerprint/registerBiometric', json=json, params=params, **kw)

class _OauthToken(_Namespace):

    async def get_by_auth_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/token/getByAuthCode', json=json, params=params, **kw)
    async def get_by_wepod_token(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/token/getByWepodToken', json=json, params=params, **kw)
    async def refresh(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/token/refresh', json=json, params=params, **kw)
    async def refresh_by_biometric(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/token/refreshByBiometric', json=json, params=params, **kw)
    async def revoke_on_s_s_o(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/token/revokeOnSSO', json=json, params=params, **kw)

class _OauthTotp(_Namespace):

    async def activate(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/totp/activate', json=json, params=params, **kw)
    async def get_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/totp/getStatus', json=json, params=params, **kw)
    async def register(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/totp/register', json=json, params=params, **kw)
    async def revoke(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/totp/revoke', json=json, params=params, **kw)

class _OauthTwoFactorAuth(_Namespace):

    async def disable(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/twoFactorAuth/disable', json=json, params=params, **kw)
    async def enable(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/twoFactorAuth/enable', json=json, params=params, **kw)

class _OauthUser(_Namespace):

    async def change_mobile_number(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/user/changeMobileNumber', json=json, params=params, **kw)
    async def change_mobile_number_by_video(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/user/changeMobileNumberByVideo', json=json, params=params, **kw)
    async def create_signature(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/user/createSignature', json=json, params=params, **kw)
    async def delete_profile_image(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/user/deleteProfileImage', json=json, params=params, **kw)
    async def get_educations(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/user/getEducations', json=json, params=params, **kw)
    async def get_file_detail(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/user/getFileDetail', json=json, params=params, **kw)
    async def get_jobs(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/user/getJobs', json=json, params=params, **kw)
    async def get_user_file_group(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/user/getUserFileGroup', json=json, params=params, **kw)
    async def inquiry_change_mobile_number(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/user/inquiryChangeMobileNumber', json=json, params=params, **kw)
    async def inquiry_change_mobile_number_fee(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/user/inquiryChangeMobileNumberFee', json=json, params=params, **kw)
    async def inquiry_change_password(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/oauth2/api/v4/user/inquiryChangePassword', json=json, params=params, **kw)
    async def prepare(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/user/prepare', json=json, params=params, **kw)
    async def request_change_password(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/user/requestChangePassword', json=json, params=params, **kw)
    async def update_extra_profile_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/user/updateExtraProfileInfo', json=json, params=params, **kw)
    async def update_profile(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/user/updateProfile', json=json, params=params, **kw)
    async def update_profile_image(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/user/updateProfileImage', json=json, params=params, **kw)

class _OauthUserOptions(_Namespace):

    async def set_currency(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/oauth2/api/v4/userOptions/setCurrency', json=json, params=params, **kw)

class _Shaparak(_Namespace):

    async def add_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Shaparak/addCard', json=json, params=params, **kw)
    async def card_enrollment(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Shaparak/cardEnrollment', json=json, params=params, **kw)
    async def get_destination_card_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Shaparak/getDestinationCardInfo', json=json, params=params, **kw)
    async def get_user_cards(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Shaparak/getUserCards', json=json, params=params, **kw)
    async def remove_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Shaparak/removeCard', json=json, params=params, **kw)
    async def request_app_reactivation(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Shaparak/requestAppReactivation', json=json, params=params, **kw)
    async def request_card_enrollment(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Shaparak/requestCardEnrollment', json=json, params=params, **kw)
    async def request_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Shaparak/requestOtp', json=json, params=params, **kw)
    async def transaction_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Shaparak/transactionInquiry', json=json, params=params, **kw)
    async def transactions_report(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Shaparak/transactionsReport', json=json, params=params, **kw)
    async def transfer(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Shaparak/transfer', json=json, params=params, **kw)

class _Sheba(_Namespace):

    async def add_destination_sheba(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Sheba/addDestinationSheba', json=json, params=params, **kw)
    async def id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('DELETE', '/api/Sheba/deleteDestinationSheba/{id}', json=json, params=params, **kw)
    async def get_destination_shebas(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Sheba/getDestinationShebas', json=json, params=params, **kw)
    async def get_other_banks_iban_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Sheba/getOtherBanksIbanInfo', json=json, params=params, **kw)
    async def sheba(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Sheba/getShebaInfo/{sheba}', json=json, params=params, **kw)
    async def update_destination_sheba(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Sheba/updateDestinationSheba', json=json, params=params, **kw)

class _Shipping(_Namespace):

    async def delivery_options(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/shipping/deliveryOptions', json=json, params=params, **kw)
    async def get_last_order_tracking_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/shipping/getLastOrderTrackingId', json=json, params=params, **kw)
    async def get_order(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/shipping/getOrder', json=json, params=params, **kw)

class _SmartTransfer(_Namespace):

    async def customer_deposit_transfer_type_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/SmartTransfer/CustomerDepositTransferTypeList', json=json, params=params, **kw)
    async def card_to_sheba(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/SmartTransfer/cardToSheba', json=json, params=params, **kw)
    async def customer_deposit_detect_input_type(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/SmartTransfer/customerDepositDetectInputType', json=json, params=params, **kw)
    async def deposit_to_sheba(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/SmartTransfer/depositToSheba', json=json, params=params, **kw)
    async def detect_input_type(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/SmartTransfer/detectInputType', json=json, params=params, **kw)
    async def frequent_transactions(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/SmartTransfer/frequentTransactions', json=json, params=params, **kw)
    async def generate_transferq_r_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/SmartTransfer/generateTransferqRCode', json=json, params=params, **kw)
    async def get_user_transferq_r_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/SmartTransfer/getUserTransferqRCode', json=json, params=params, **kw)
    async def inquiry_transferq_r_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/SmartTransfer/inquiryTransferqRCode', json=json, params=params, **kw)

class _UserDebit(_Namespace):

    async def get_user_total_loan_debits(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/UserDebit/getUserTotalLoanDebits', json=json, params=params, **kw)

class _Usergroups(_Namespace):

    async def files(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/usergroups/{userGroupHash}/files?uniqueName=false', json=json, params=params, **kw)
    async def images(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/usergroups/{userGroupHash}/images?uniqueName=false', json=json, params=params, **kw)
    async def files_2(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/usergroups/{usergroup}/files', json=json, params=params, **kw)

class _Wallet(_Namespace):

    async def get_transaction_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/GetTransactionId', json=json, params=params, **kw)
    async def charge_wallet_by_hash(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/chargeWalletByHash', json=json, params=params, **kw)
    async def charge_wallet_types_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/chargeWalletTypesList', json=json, params=params, **kw)
    async def confirm_settlement(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/confirmSettlement', json=json, params=params, **kw)
    async def confirm_sheba_transfer(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/confirmShebaTransfer', json=json, params=params, **kw)
    async def confirm_wepod_transfer(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/confirmWepodTransfer', json=json, params=params, **kw)
    async def get_account_credit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/getAccountCredit', json=json, params=params, **kw)
    async def get_credit_with_sign(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/getCreditWithSign', json=json, params=params, **kw)
    async def get_invoice_payment_methods(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/getInvoicePaymentMethods', json=json, params=params, **kw)
    async def get_transfer_to_contacts(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/getTransferToContacts', json=json, params=params, **kw)
    async def pol_transfer_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/polTransferList', json=json, params=params, **kw)
    async def request_pol_transfer_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/requestPolTransferOtp', json=json, params=params, **kw)
    async def request_settlement_by_tool_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/requestSettlementByToolId', json=json, params=params, **kw)
    async def request_sheba_transfer_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/requestShebaTransferOtp', json=json, params=params, **kw)
    async def request_wepod_transfer_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/requestWepodTransferOtp', json=json, params=params, **kw)
    async def sheba_transaction_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/shebaTransactionInquiry', json=json, params=params, **kw)
    async def sheba_transfer(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/shebaTransfer', json=json, params=params, **kw)
    async def wepod_transaction_inquiry(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/wepodTransactionInquiry', json=json, params=params, **kw)
    async def wepod_transfer(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/wepodTransfer', json=json, params=params, **kw)
    async def get_transfer_from_contact_to_me_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, **kw) -> Any:
        return await self._c._request('GET', '/api/wallet/getTransferFromContactToMeList', json=json, params=params, **kw)


NAMESPACES = {
    'address': _Address,
    'agreement': _Agreement,
    'billing': _Billing,
    'cheque': _Cheque,
    'club_club': _ClubClub,
    'club_discount_code': _ClubDiscountCode,
    'club_faq': _ClubFaq,
    'club_gift_code': _ClubGiftCode,
    'club_rating': _ClubRating,
    'club_referral': _ClubReferral,
    'club_reward_campaign': _ClubRewardCampaign,
    'club_ticketing': _ClubTicketing,
    'configuration': _Configuration,
    'contact': _Contact,
    'cyber_card': _CyberCard,
    'debit_card': _DebitCard,
    'deposit': _Deposit,
    'digital_card': _DigitalCard,
    'direct_debit': _DirectDebit,
    'gift_card': _GiftCard,
    'in_app_messaging': _InAppMessaging,
    'landing': _Landing,
    'loan': _Loan,
    'notification_status': _NotificationStatus,
    'oauth_auth': _OauthAuth,
    'oauth_claim': _OauthClaim,
    'oauth_debt': _OauthDebt,
    'oauth_device': _OauthDevice,
    'oauth_financial_level': _OauthFinancialLevel,
    'oauth_fingerprint': _OauthFingerprint,
    'oauth_token': _OauthToken,
    'oauth_totp': _OauthTotp,
    'oauth_two_factor_auth': _OauthTwoFactorAuth,
    'oauth_user': _OauthUser,
    'oauth_user_options': _OauthUserOptions,
    'shaparak': _Shaparak,
    'sheba': _Sheba,
    'shipping': _Shipping,
    'smart_transfer': _SmartTransfer,
    'user_debit': _UserDebit,
    'usergroups': _Usergroups,
    'wallet': _Wallet,
}
