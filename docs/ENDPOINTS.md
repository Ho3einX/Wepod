فهرست اندپوینت‌ها (260 مورد در 42 فضای‌نام)


address  (client.address)  [8]

| متد | تابع | مسیر |
|---|---|---|
| POST | address.add_address() | /api/Address/addAddress |
| POST | address.delete_address() | /api/Address/deleteAddress |
| POST | address.get_address_list() | /api/Address/getAddressList |
| GET | address.get_city_list() | /api/Address/getCityList |
| GET | address.get_default_address() | /api/Address/getDefaultAddress |
| GET | address.get_state_list() | /api/Address/getStateList |
| POST | address.set_default_address() | /api/Address/setDefaultAddress |
| POST | address.update_address() | /api/Address/updateAddress |

agreement  (client.agreement)  [6]

| متد | تابع | مسیر |
|---|---|---|
| POST | agreement.confirm_cheque_agreement() | /api/Agreement/confirmChequeAgreement |
| POST | agreement.confirm_validation_inquiry_agreement() | /api/Agreement/confirmValidationInquiryAgreement |
| GET | agreement.get_cheque_agreement() | /api/Agreement/getChequeAgreement |
| GET | agreement.get_micro_loan_agreement() | /api/Agreement/getMicroLoanAgreement |
| GET | agreement.get_saving_plan_agreement() | /api/Agreement/getSavingPlanAgreement |
| GET | agreement.get_validation_inquiry_agreement() | /api/agreement/getValidationInquiryAgreement |

billing  (client.billing)  [9]

| متد | تابع | مسیر |
|---|---|---|
| GET | billing.account_bill_report_request_inquiry() | /api/Billing/accountBillReportRequestInquiry |
| GET | billing.get_account_bill_with_aggregations() | /api/Billing/getAccountBillWithAggregations |
| POST | billing.get_account_bill_with_sign() | /api/Billing/getAccountBillWithSign |
| POST | billing.get_credit_invoice_list() | /api/Billing/getCreditInvoiceList |
| GET | billing.get_cyber_gift_cards_invoice_list() | /api/Billing/getCyberGiftCardsInvoiceList |
| GET | billing.get_gift_cards_invoice_list() | /api/Billing/getGiftCardsInvoiceList |
| GET | billing.get_pay_bills() | /api/Billing/getPayBills |
| POST | billing.list_settlements() | /api/Billing/listSettlements |
| POST | billing.register_account_bill_report_request() | /api/Billing/registerAccountBillReportRequest |

cheque  (client.cheque)  [7]

| متد | تابع | مسیر |
|---|---|---|
| GET | cheque.cheque_carriers_inquiry() | /api/Cheque/chequeCarriersInquiry |
| POST | cheque.cheque_service_accessiblity_check() | /api/Cheque/chequeServiceAccessiblityCheck |
| GET | cheque.cheque_status_inquiry() | /api/Cheque/chequeStatusInquiry |
| GET | cheque.cheque_transfer_preview() | /api/Cheque/chequeTransferPreview |
| POST | cheque.cheque_transfer_request() | /api/Cheque/chequeTransferRequest |
| GET | cheque.get_cheque_transfer_requests() | /api/Cheque/getChequeTransferRequests |
| POST | cheque.transfer_cheque() | /api/Cheque/transferCheque |

club_club  (client.club_club)  [8]

| متد | تابع | مسیر |
|---|---|---|
| POST | club_club.buy_chips() | /marketing/api/v1/club/buyChips |
| GET | club_club.chips_generated_inquiry() | /marketing/api/v1/club/chipsGeneratedInquiry |
| GET | club_club.get_club_campaign_by_status() | /marketing/api/v1/club/getClubCampaignByStatus |
| GET | club_club.get_club_campaign_details() | /marketing/api/v1/club/getClubCampaignDetails |
| GET | club_club.get_my_club_chips() | /marketing/api/v1/club/getMyClubChips |
| GET | club_club.get_score_account() | /marketing/api/v1/club/getScoreAccount |
| GET | club_club.get_score_history() | /marketing/api/v1/club/getScoreHistory |
| GET | club_club.get_user_club_campaigns() | /marketing/api/v1/club/getUserClubCampaigns |

club_discount_code  (client.club_discount_code)  [5]

| متد | تابع | مسیر |
|---|---|---|
| GET | club_discount_code.get_categories() | /marketing/api/v1/discountCode/getCategories |
| GET | club_discount_code.get_category_detail() | /marketing/api/v1/discountCode/getCategoryDetail |
| GET | club_discount_code.get_tags() | /marketing/api/v1/discountCode/getTags |
| GET | club_discount_code.get_user_discount_codes() | /marketing/api/v1/discountCode/getUserDiscountCodes |
| POST | club_discount_code.purchase() | /marketing/api/v1/discountCode/purchase |

club_faq  (client.club_faq)  [2]

| متد | تابع | مسیر |
|---|---|---|
| GET | club_faq.get_subject_detail() | /marketing/api/v1/faq/getSubjectDetail |
| GET | club_faq.get_subjects() | /marketing/api/v1/faq/getSubjects |

club_gift_code  (client.club_gift_code)  [1]

| متد | تابع | مسیر |
|---|---|---|
| POST | club_gift_code.submit() | /marketing/api/v1/giftCode/submit |

club_rating  (client.club_rating)  [2]

| متد | تابع | مسیر |
|---|---|---|
| GET | club_rating.get_rating() | /marketing/api/v1/rating/getRating |
| POST | club_rating.submit_rating() | /marketing/api/v1/rating/submitRating |

club_referral  (client.club_referral)  [4]

| متد | تابع | مسیر |
|---|---|---|
| GET | club_referral.can_submit_referral_code() | /marketing/api/v1/referral/canSubmitReferralCode |
| POST | club_referral.cancel_referral_code() | /marketing/api/v1/referral/cancelReferralCode |
| POST | club_referral.get_or_generate_referral_code() | /marketing/api/v1/referral/getOrGenerateReferralCode |
| POST | club_referral.submit_referral_code() | /marketing/api/v1/referral/submitReferralCode |

club_reward_campaign  (client.club_reward_campaign)  [4]

| متد | تابع | مسیر |
|---|---|---|
| GET | club_reward_campaign.get_all() | /marketing/api/v1/rewardCampaign/getAll |
| GET | club_reward_campaign.get_coefficient_reward_campaign_details() | /marketing/api/v1/rewardCampaign/getCoefficientRewardCampaignDetails |
| GET | club_reward_campaign.get_package_reward_campaign_details() | /marketing/api/v1/rewardCampaign/getPackageRewardCampaignDetails |
| POST | club_reward_campaign.join() | /marketing/api/v1/rewardCampaign/join |

club_ticketing  (client.club_ticketing)  [8]

| متد | تابع | مسیر |
|---|---|---|
| GET | club_ticketing.get_overall_status() | /marketing/api/v1/ticketing/getOverallStatus |
| GET | club_ticketing.get_subject_info() | /marketing/api/v1/ticketing/getSubjectInfo |
| GET | club_ticketing.get_subjects() | /marketing/api/v1/ticketing/getSubjects |
| GET | club_ticketing.get_attachment_hashes() | /marketing/api/v2/ticketing/getAttachmentHashes |
| GET | club_ticketing.get_user_ticket_details() | /marketing/api/v2/ticketing/getUserTicketDetails |
| GET | club_ticketing.get_user_tickets() | /marketing/api/v2/ticketing/getUserTickets |
| POST | club_ticketing.add_note() | /marketing/api/v3/ticketing/addNote |
| POST | club_ticketing.create() | /marketing/api/v3/ticketing/create |

configuration  (client.configuration)  [5]

| متد | تابع | مسیر |
|---|---|---|
| GET | configuration.get_banks_info() | /api/Configuration/getBanksInfo |
| GET | configuration.get_client_version() | /api/Configuration/getClientVersion |
| GET | configuration.get_re_print_card_request_causes() | /api/Configuration/getRePrintCardRequestCauses |
| GET | configuration.get_secondary_card_request_causes() | /api/Configuration/getSecondaryCardRequestCauses |
| GET | configuration.get_transfer_purpose() | /api/Configuration/getTransferPurpose |

contact  (client.contact)  [1]

| متد | تابع | مسیر |
|---|---|---|
| POST | contact.get_contacts() | /api/Contact/getContacts |

cyber_card  (client.cyber_card)  [6]

| متد | تابع | مسیر |
|---|---|---|
| POST | cyber_card.activate_cyber_gift_card_by_user() | /api/CyberCard/activateCyberGiftCardByUser |
| POST | cyber_card.create_cyber_gift_card() | /api/CyberCard/createCyberGiftCard |
| GET | cyber_card.get_cyber_gift_card_balance() | /api/CyberCard/getCyberGiftCardBalance |
| POST | cyber_card.get_cyber_gift_cards() | /api/CyberCard/getCyberGiftCards |
| POST | cyber_card.get_received_cyber_gift_cards() | /api/CyberCard/getReceivedCyberGiftCards |
| POST | cyber_card.share_cyber_card_by_sms() | /api/CyberCard/shareCyberCardBySms |

debit_card  (client.debit_card)  [5]

| متد | تابع | مسیر |
|---|---|---|
| POST | debit_card.add_destination_card() | /api/DebitCard/addDestinationCard |
| POST | debit_card.edit_destination_card() | /api/DebitCard/editDestinationCard |
| GET | debit_card.card() | /api/DebitCard/getCardInfo/{card} |
| GET | debit_card.get_cards() | /api/DebitCard/getCards |
| DELETE | debit_card.id() | /api/DebitCard/removeDestinationCard/{id} |

deposit  (client.deposit)  [15]

| متد | تابع | مسیر |
|---|---|---|
| POST | deposit.customer_deposit_satna_transfer() | /api/Deposit/CustomerDepositSatnaTransfer |
| POST | deposit.add_deposit_number() | /api/Deposit/addDepositNumber |
| GET | deposit.customer_deposit_paya_transaction_inquiry() | /api/Deposit/customerDepositPayaTransactionInquiry |
| POST | deposit.customer_deposit_paya_transfer() | /api/Deposit/customerDepositPayaTransfer |
| GET | deposit.customer_deposit_pol_transaction_inquiry() | /api/Deposit/customerDepositPolTransactionInquiry |
| POST | deposit.customer_deposit_pol_transfer() | /api/Deposit/customerDepositPolTransfer |
| GET | deposit.customer_deposit_satna_transaction_inquiry() | /api/Deposit/customerDepositSatnaTransactionInquiry |
| POST | deposit.delete_deposit_number() | /api/Deposit/deleteDepositNumber |
| GET | deposit.get_account_list() | /api/Deposit/getAccountList |
| GET | deposit.get_customer_aggregated_accounts() | /api/Deposit/getCustomerAggregatedAccounts |
| GET | deposit.get_customer_deposit_transactions() | /api/Deposit/getCustomerDepositTransactions |
| GET | deposit.get_customer_deposits() | /api/Deposit/getCustomerDeposits |
| POST | deposit.get_deposits() | /api/Deposit/getDeposits |
| GET | deposit.get_user_deposit_numbers() | /api/Deposit/getUserDepositNumbers |
| POST | deposit.update_deposit_number() | /api/Deposit/updateDepositNumber |

digital_card  (client.digital_card)  [16]

| متد | تابع | مسیر |
|---|---|---|
| POST | digital_card.block_card() | /api/DigitalCard/blockCard |
| POST | digital_card.change_digital_card_pin() | /api/DigitalCard/changeDigitalCardPin |
| POST | digital_card.change_physical_card_pin() | /api/DigitalCard/changePhysicalCardPin |
| POST | digital_card.get_digital_card_otp_code() | /api/DigitalCard/getDigitalCardOtpCode |
| POST | digital_card.get_physical_card_otp_code() | /api/DigitalCard/getPhysicalCardOtpCode |
| GET | digital_card.get_re_print_card_issuance_cost() | /api/DigitalCard/getRePrintCardIssuanceCost |
| GET | digital_card.get_secondary_card_issuance_cost() | /api/DigitalCard/getSecondaryCardIssuanceCost |
| POST | digital_card.request_card_renewal() | /api/DigitalCard/requestCardRenewal |
| POST | digital_card.request_digital_card() | /api/DigitalCard/requestDigitalCard |
| POST | digital_card.request_physical_card() | /api/DigitalCard/requestPhysicalCard |
| POST | digital_card.request_secondary_card() | /api/DigitalCard/requestSecondaryCard |
| POST | digital_card.reset_digital_card_pin() | /api/DigitalCard/resetDigitalCardPin |
| POST | digital_card.reset_physical_card_pin() | /api/DigitalCard/resetPhysicalCardPin |
| POST | digital_card.verify_delivery_code() | /api/DigitalCard/verifyDeliveryCode |
| POST | digital_card.verify_digital_card_otp_code() | /api/DigitalCard/verifyDigitalCardOtpCode |
| POST | digital_card.verify_physical_card_otp_code() | /api/DigitalCard/verifyPhysicalCardOtpCode |

direct_debit  (client.direct_debit)  [2]

| متد | تابع | مسیر |
|---|---|---|
| GET | direct_debit.get_direct_debit_options() | /api/DirectDebit/getDirectDebitOptions |
| POST | direct_debit.revoke_direct_debit() | /api/DirectDebit/revokeDirectDebit |

gift_card  (client.gift_card)  [6]

| متد | تابع | مسیر |
|---|---|---|
| POST | gift_card.activate_gift_card() | /api/GiftCard/activateGiftCard |
| POST | gift_card.create_gift_card() | /api/GiftCard/createGiftCard |
| GET | gift_card.get_gift_card_categories() | /api/GiftCard/getGiftCardCategories |
| GET | gift_card.category_id() | /api/GiftCard/getGiftCardCategory/{categoryId} |
| GET | gift_card.get_gift_types_list() | /api/GiftCard/getGiftTypesList |
| GET | gift_card.gift_type_status_inquiry() | /api/GiftCard/giftTypeStatusInquiry |

in_app_messaging  (client.in_app_messaging)  [1]

| متد | تابع | مسیر |
|---|---|---|
| GET | in_app_messaging.get_user_campaigns() | /api/InAppMessaging/getUserCampaigns |

landing  (client.landing)  [5]

| متد | تابع | مسیر |
|---|---|---|
| POST | landing.get_user_auto_card_request_status() | /api/Landing/getUserAutoCardRequestStatus |
| GET | landing.get_user_init_info() | /api/Landing/getUserInitInfo |
| GET | landing.initial_flow_state_inquiry() | /api/Landing/initialFlowStateInquiry |
| POST | landing.process_initial_flow_state() | /api/Landing/processInitialFlowState |
| POST | landing.set_user_auto_card_request_choice() | /api/Landing/setUserAutoCardRequestChoice |

loan  (client.loan)  [39]

| متد | تابع | مسیر |
|---|---|---|
| POST | loan.apply_contract() | /api/Loan/applyContract |
| POST | loan.assurance_gateway() | /api/Loan/assuranceGateway |
| POST | loan.basic_check_usage_credit_validation() | /api/Loan/basicCheckUsageCreditValidation |
| POST | loan.calculate_moravedeh_credit() | /api/Loan/calculateMoravedehCredit |
| POST | loan.cancel_assuranced_loan() | /api/Loan/cancelAssurancedLoan |
| POST | loan.check_usage_credit_validation() | /api/Loan/checkUsageCreditValidation |
| POST | loan.confirm_digital_commission_expire() | /api/Loan/confirmDigitalCommissionExpire |
| POST | loan.confirmed_assurance_expired_bottom_sheet() | /api/Loan/confirmedAssuranceExpiredBottomSheet |
| POST | loan.extend_contract_due_date() | /api/Loan/extendContractDueDate |
| POST | loan.extend_payment() | /api/Loan/extendPayment |
| GET | loan.get_assurance_info_list() | /api/Loan/getAssuranceInfoList |
| GET | loan.get_assurance_landing_info() | /api/Loan/getAssuranceLandingInfo |
| GET | loan.get_cheque_assurance_catalog() | /api/Loan/getChequeAssuranceCatalog |
| GET | loan.get_cheque_assurance_steps_info() | /api/Loan/getChequeAssuranceStepsInfo |
| GET | loan.get_contract_detail_event_info() | /api/Loan/getContractDetailEventInfo |
| GET | loan.get_contract_detail_info() | /api/Loan/getContractDetailInfo |
| GET | loan.get_contract_info() | /api/Loan/getContractInfo |
| GET | loan.get_contract_landing_info() | /api/Loan/getContractLandingInfo |
| GET | loan.get_contracts() | /api/Loan/getContracts |
| GET | loan.get_credit_card_contract_info() | /api/Loan/getCreditCardContractInfo |
| GET | loan.get_extend_payment_invoice() | /api/Loan/getExtendPaymentInvoice |
| GET | loan.get_income_received_contract_info() | /api/Loan/getIncomeReceivedContractInfo |
| GET | loan.get_installments() | /api/Loan/getInstallments |
| GET | loan.get_installments_detail() | /api/Loan/getInstallmentsDetail |
| GET | loan.get_loan_contract_agreement_list() | /api/Loan/getLoanContractAgreementList |
| GET | loan.get_loan_financial_info() | /api/Loan/getLoanFinancialInfo |
| GET | loan.get_loan_list() | /api/Loan/getLoanList |
| GET | loan.get_loan_payable_amount() | /api/Loan/getLoanPayableAmount |
| GET | loan.get_partial_pay_installment_invoice() | /api/Loan/getPartialPayInstallmentInvoice |
| GET | loan.get_suggested_contracts() | /api/Loan/getSuggestedContracts |
| POST | loan.get_usage_credit_timeline() | /api/Loan/getUsageCreditTimeline |
| POST | loan.partial_pay_installment() | /api/Loan/partialPayInstallment |
| POST | loan.pay_installment() | /api/Loan/payInstallment |
| POST | loan.pay_invoice_by_contract_no() | /api/Loan/payInvoiceByContractNo |
| POST | loan.pay_loan_pre_settlement() | /api/Loan/payLoanPreSettlement |
| POST | loan.plan_based_calculator() | /api/Loan/planBasedCalculator |
| POST | loan.remove_user_from_contract() | /api/Loan/removeUserFromContract |
| POST | loan.request_next_contract() | /api/Loan/requestNextContract |
| POST | loan.revoke_loan() | /api/Loan/revokeLoan |

notification_status  (client.notification_status)  [2]

| متد | تابع | مسیر |
|---|---|---|
| GET | notification_status.get_sms_notification_status() | /api/NotificationStatus/getSmsNotificationStatus |
| POST | notification_status.set_sms_notification_status() | /api/NotificationStatus/setSmsNotificationStatus |

oauth_auth  (client.oauth_auth)  [4]

| متد | تابع | مسیر |
|---|---|---|
| POST | oauth_auth.authorize() | /oauth2/api/v4/auth/authorize |
| POST | oauth_auth.validate_username() | /oauth2/api/v4/auth/validateUsername |
| POST | oauth_auth.verify() | /oauth2/api/v4/auth/verify |
| POST | oauth_auth.verify_user_with_image() | /oauth2/api/v4/auth/verifyUserWithImage |

oauth_claim  (client.oauth_claim)  [1]

| متد | تابع | مسیر |
|---|---|---|
| GET | oauth_claim.is_user_on_white_list() | /oauth2/api/v1/claim/isUserOnWhiteList |

oauth_debt  (client.oauth_debt)  [1]

| متد | تابع | مسیر |
|---|---|---|
| POST | oauth_debt.pay_debt() | /oauth2/api/v4/debt/payDebt |

oauth_device  (client.oauth_device)  [3]

| متد | تابع | مسیر |
|---|---|---|
| GET | oauth_device.get_all() | /oauth2/api/v4/device/getAll |
| POST | oauth_device.logout() | /oauth2/api/v4/device/logout |
| POST | oauth_device.terminate_all() | /oauth2/api/v4/device/terminateAll |

oauth_financial_level  (client.oauth_financial_level)  [1]

| متد | تابع | مسیر |
|---|---|---|
| GET | oauth_financial_level.get_user_financial_status() | /oauth2/api/v4/financialLevel/getUserFinancialStatus |

oauth_fingerprint  (client.oauth_fingerprint)  [2]

| متد | تابع | مسیر |
|---|---|---|
| POST | oauth_fingerprint.disable_biometric() | /oauth2/api/v4/fingerprint/disableBiometric |
| POST | oauth_fingerprint.register_biometric() | /oauth2/api/v4/fingerprint/registerBiometric |

oauth_token  (client.oauth_token)  [5]

| متد | تابع | مسیر |
|---|---|---|
| POST | oauth_token.get_by_auth_code() | /oauth2/api/v4/token/getByAuthCode |
| POST | oauth_token.get_by_wepod_token() | /oauth2/api/v4/token/getByWepodToken |
| POST | oauth_token.refresh() | /oauth2/api/v4/token/refresh |
| POST | oauth_token.refresh_by_biometric() | /oauth2/api/v4/token/refreshByBiometric |
| GET | oauth_token.revoke_on_s_s_o() | /oauth2/api/v4/token/revokeOnSSO |

oauth_totp  (client.oauth_totp)  [4]

| متد | تابع | مسیر |
|---|---|---|
| POST | oauth_totp.activate() | /oauth2/api/v4/totp/activate |
| GET | oauth_totp.get_status() | /oauth2/api/v4/totp/getStatus |
| POST | oauth_totp.register() | /oauth2/api/v4/totp/register |
| POST | oauth_totp.revoke() | /oauth2/api/v4/totp/revoke |

oauth_two_factor_auth  (client.oauth_two_factor_auth)  [2]

| متد | تابع | مسیر |
|---|---|---|
| POST | oauth_two_factor_auth.disable() | /oauth2/api/v4/twoFactorAuth/disable |
| POST | oauth_two_factor_auth.enable() | /oauth2/api/v4/twoFactorAuth/enable |

oauth_user  (client.oauth_user)  [16]

| متد | تابع | مسیر |
|---|---|---|
| POST | oauth_user.change_mobile_number() | /oauth2/api/v4/user/changeMobileNumber |
| POST | oauth_user.change_mobile_number_by_video() | /oauth2/api/v4/user/changeMobileNumberByVideo |
| POST | oauth_user.create_signature() | /oauth2/api/v4/user/createSignature |
| POST | oauth_user.delete_profile_image() | /oauth2/api/v4/user/deleteProfileImage |
| GET | oauth_user.get_educations() | /oauth2/api/v4/user/getEducations |
| GET | oauth_user.get_file_detail() | /oauth2/api/v4/user/getFileDetail |
| GET | oauth_user.get_jobs() | /oauth2/api/v4/user/getJobs |
| GET | oauth_user.get_user_file_group() | /oauth2/api/v4/user/getUserFileGroup |
| GET | oauth_user.inquiry_change_mobile_number() | /oauth2/api/v4/user/inquiryChangeMobileNumber |
| GET | oauth_user.inquiry_change_mobile_number_fee() | /oauth2/api/v4/user/inquiryChangeMobileNumberFee |
| GET | oauth_user.inquiry_change_password() | /oauth2/api/v4/user/inquiryChangePassword |
| POST | oauth_user.prepare() | /oauth2/api/v4/user/prepare |
| POST | oauth_user.request_change_password() | /oauth2/api/v4/user/requestChangePassword |
| POST | oauth_user.update_extra_profile_info() | /oauth2/api/v4/user/updateExtraProfileInfo |
| POST | oauth_user.update_profile() | /oauth2/api/v4/user/updateProfile |
| POST | oauth_user.update_profile_image() | /oauth2/api/v4/user/updateProfileImage |

oauth_user_options  (client.oauth_user_options)  [1]

| متد | تابع | مسیر |
|---|---|---|
| POST | oauth_user_options.set_currency() | /oauth2/api/v4/userOptions/setCurrency |

shaparak  (client.shaparak)  [11]

| متد | تابع | مسیر |
|---|---|---|
| POST | shaparak.add_card() | /api/Shaparak/addCard |
| POST | shaparak.card_enrollment() | /api/Shaparak/cardEnrollment |
| GET | shaparak.get_destination_card_info() | /api/Shaparak/getDestinationCardInfo |
| GET | shaparak.get_user_cards() | /api/Shaparak/getUserCards |
| POST | shaparak.remove_card() | /api/Shaparak/removeCard |
| POST | shaparak.request_app_reactivation() | /api/Shaparak/requestAppReactivation |
| POST | shaparak.request_card_enrollment() | /api/Shaparak/requestCardEnrollment |
| POST | shaparak.request_otp() | /api/Shaparak/requestOtp |
| GET | shaparak.transaction_inquiry() | /api/Shaparak/transactionInquiry |
| GET | shaparak.transactions_report() | /api/Shaparak/transactionsReport |
| POST | shaparak.transfer() | /api/Shaparak/transfer |

sheba  (client.sheba)  [6]

| متد | تابع | مسیر |
|---|---|---|
| POST | sheba.add_destination_sheba() | /api/Sheba/addDestinationSheba |
| DELETE | sheba.id() | /api/Sheba/deleteDestinationSheba/{id} |
| GET | sheba.get_destination_shebas() | /api/Sheba/getDestinationShebas |
| GET | sheba.get_other_banks_iban_info() | /api/Sheba/getOtherBanksIbanInfo |
| POST | sheba.sheba() | /api/Sheba/getShebaInfo/{sheba} |
| POST | sheba.update_destination_sheba() | /api/Sheba/updateDestinationSheba |

shipping  (client.shipping)  [3]

| متد | تابع | مسیر |
|---|---|---|
| GET | shipping.delivery_options() | /api/shipping/deliveryOptions |
| GET | shipping.get_last_order_tracking_id() | /api/shipping/getLastOrderTrackingId |
| GET | shipping.get_order() | /api/shipping/getOrder |

smart_transfer  (client.smart_transfer)  [9]

| متد | تابع | مسیر |
|---|---|---|
| GET | smart_transfer.customer_deposit_transfer_type_list() | /api/SmartTransfer/CustomerDepositTransferTypeList |
| POST | smart_transfer.card_to_sheba() | /api/SmartTransfer/cardToSheba |
| GET | smart_transfer.customer_deposit_detect_input_type() | /api/SmartTransfer/customerDepositDetectInputType |
| POST | smart_transfer.deposit_to_sheba() | /api/SmartTransfer/depositToSheba |
| GET | smart_transfer.detect_input_type() | /api/SmartTransfer/detectInputType |
| GET | smart_transfer.frequent_transactions() | /api/SmartTransfer/frequentTransactions |
| POST | smart_transfer.generate_transferq_r_code() | /api/SmartTransfer/generateTransferqRCode |
| GET | smart_transfer.get_user_transferq_r_code() | /api/SmartTransfer/getUserTransferqRCode |
| POST | smart_transfer.inquiry_transferq_r_code() | /api/SmartTransfer/inquiryTransferqRCode |

user_debit  (client.user_debit)  [1]

| متد | تابع | مسیر |
|---|---|---|
| GET | user_debit.get_user_total_loan_debits() | /api/UserDebit/getUserTotalLoanDebits |

usergroups  (client.usergroups)  [3]

| متد | تابع | مسیر |
|---|---|---|
| POST | usergroups.files() | /api/usergroups/{userGroupHash}/files?uniqueName=false |
| POST | usergroups.images() | /api/usergroups/{userGroupHash}/images?uniqueName=false |
| POST | usergroups.files_2() | /api/usergroups/{usergroup}/files |

wallet  (client.wallet)  [20]

| متد | تابع | مسیر |
|---|---|---|
| GET | wallet.get_transaction_id() | /api/Wallet/GetTransactionId |
| POST | wallet.charge_wallet_by_hash() | /api/Wallet/chargeWalletByHash |
| GET | wallet.charge_wallet_types_list() | /api/Wallet/chargeWalletTypesList |
| POST | wallet.confirm_settlement() | /api/Wallet/confirmSettlement |
| POST | wallet.confirm_sheba_transfer() | /api/Wallet/confirmShebaTransfer |
| POST | wallet.confirm_wepod_transfer() | /api/Wallet/confirmWepodTransfer |
| GET | wallet.get_account_credit() | /api/Wallet/getAccountCredit |
| GET | wallet.get_credit_with_sign() | /api/Wallet/getCreditWithSign |
| GET | wallet.get_invoice_payment_methods() | /api/Wallet/getInvoicePaymentMethods |
| GET | wallet.get_transfer_to_contacts() | /api/Wallet/getTransferToContacts |
| GET | wallet.pol_transfer_list() | /api/Wallet/polTransferList |
| POST | wallet.request_pol_transfer_otp() | /api/Wallet/requestPolTransferOtp |
| POST | wallet.request_settlement_by_tool_id() | /api/Wallet/requestSettlementByToolId |
| POST | wallet.request_sheba_transfer_otp() | /api/Wallet/requestShebaTransferOtp |
| POST | wallet.request_wepod_transfer_otp() | /api/Wallet/requestWepodTransferOtp |
| GET | wallet.sheba_transaction_inquiry() | /api/Wallet/shebaTransactionInquiry |
| POST | wallet.sheba_transfer() | /api/Wallet/shebaTransfer |
| GET | wallet.wepod_transaction_inquiry() | /api/Wallet/wepodTransactionInquiry |
| POST | wallet.wepod_transfer() | /api/Wallet/wepodTransfer |
| GET | wallet.get_transfer_from_contact_to_me_list() | /api/wallet/getTransferFromContactToMeList |
