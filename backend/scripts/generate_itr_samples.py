#!/usr/bin/env python3
"""
Generate sample/template ITR files showing the expected data structure
"""

import json
from pathlib import Path

def generate_sample_itr_files():
    """Generate sample ITR data templates for each form"""
    
    samples_dir = Path('/workspaces/Automated_Tax_Filling_agant/backend/data/itr_samples')
    samples_dir.mkdir(exist_ok=True)
    
    # Templates for each ITR form
    
    # ITR-1 Sample
    itr1_sample = {
        "ITR": {
            "ITR1": {
                "CreationInfo": {
                    "SWVersionNo": "1.7",
                    "JSONCreatedBy": "Automated Tax Filling Agent",
                    "JSONCreationDate": "2026-05-05"
                },
                "Form_ITR1": {
                    "FormName": "ITR-1",
                    "FormQtrMnth": "12",  # Full year return
                    "FormYear": "2025"
                },
                "PersonalInfo": {
                    "PAN": "ABCDE1234F",
                    "Name": "John Doe",
                    "Address": {
                        "ResidentialStatus": "RES",  # Resident
                        "AddressLine1": "123 Main Street",
                        "AddressLine2": "Apt 4B",
                        "City": "New York",
                        "State": "NY",
                        "PinCode": "10001"
                    },
                    "Email": "john@example.com",
                    "Phone": "+1234567890"
                },
                "FilingStatus": {
                    "AssessmentYear": "2025-26",
                    "ReturnType": "O",  # Original Return
                    "LastModifiedDate": "2026-05-05"
                },
                "ITR1_IncomeDeductions": {
                    "AggregateIncome": 1500000,
                    "SalaryIncome": 1200000,
                    "HousePropertyIncome": 200000,
                    "InterestOnSavings": 50000,
                    "OtherSources": 50000,
                    "GrossTotal": 1500000
                },
                "Schedule80C": {
                    "LifeInsurancePremium": 50000,
                    "PPFContribution": 50000,
                    "MutualFundSIP": 50000,
                    "TotalChapVIADeduction": 150000
                },
                "Schedule80D": {
                    "MediclaimPremium": 25000,
                    "ParentMediclaimPremium": 25000
                },
                "TaxPaid": {
                    "TDSOnSalary": 35000,
                    "AdvanceTax": 20000,
                    "TotalTaxPaid": 55000
                },
                "Refund": {
                    "RefundAmount": 12000,
                    "RefundMode": "T",  # Transfer to Bank Account
                    "BankAccountNumber": "9876543210123456"
                }
            }
        }
    }
    
    # ITR-3 Sample (Business)
    itr3_sample = {
        "ITR": {
            "ITR3": {
                "CreationInfo": {
                    "SWVersionNo": "1.3",
                    "JSONCreatedBy": "Automated Tax Filling Agent",
                    "JSONCreationDate": "2026-05-05"
                },
                "PersonalInfo": {
                    "PAN": "BCDEF2345G",
                    "Name": "Jane Smith",
                    "BusinessName": "Smith Consulting LLC"
                },
                "ScheduleBP": {
                    "BusinessDescription": "Professional Consulting Services",
                    "DateOfCommencementOfBusiness": "2015-01-01",
                    "Nature": "Service",
                    "GrossProfit": 500000,
                    "NetProfit": 350000
                },
                "ScheduleBA": {
                    "RevenueFromOperations": 1000000,
                    "OtherIncome": 50000,
                    "EmployeeExpense": 200000,
                    "RentExpense": 100000,
                    "Depreciation": 50000,
                    "ProfessionalFees": 30000,
                    "InterestPaid": 20000,
                    "NetProfit": 350000
                },
                "ScheduleCG": {
                    "LongTermCapitalGain": 100000,
                    "ShortTermCapitalGain": 50000,
                    "NetCapitalGain": 150000
                }
            }
        }
    }
    
    # ITR-6 Sample (Company)
    itr6_sample = {
        "ITR": {
            "ITR6": {
                "CreationInfo": {
                    "SWVersionNo": "1.3",
                    "JSONCreatedBy": "Automated Tax Filling Agent",
                    "JSONCreationDate": "2026-05-05"
                },
                "CompanyInfo": {
                    "CompanyName": "ABC Corporation Ltd",
                    "CIN": "L12345MH2010PLC123456",
                    "RegisteredOffice": "Mumbai",
                    "AccountingYear": "FY 2025-26"
                },
                "FinancialStatements": {
                    "TotalRevenue": 50000000,
                    "NetProfit": 5000000,
                    "TotalAssets": 100000000,
                    "TotalLiabilities": 40000000
                },
                "DirectorsInfo": {
                    "DirectorCount": 3,
                    "DirectorDetails": [
                        {
                            "DirectorPAN": "ABCDE1111A",
                            "DirectorName": "Director One",
                            "AppointmentDate": "2015-01-01"
                        }
                    ]
                },
                "ShareholdingPattern": {
                    "PromotorHolding": 500000,
                    "AssociateCompany": 200000,
                    "PublicShareholders": 800000,
                    "TotalShares": 1500000
                }
            }
        }
    }
    
    # Save samples
    samples = {
        '1': itr1_sample,
        '3': itr3_sample,
        '6': itr6_sample
    }
    
    for form_num, sample_data in samples.items():
        filename = samples_dir / f'itr{form_num}_sample_data.json'
        with open(filename, 'w') as f:
            json.dump(sample_data, f, indent=2)
        print(f"✓ Created {filename}")
    
    # Create an index file
    index = {
        "samples": {
            "ITR-1": {
                "description": "Sample data for ITR-1 (Salaried Individual)",
                "file": "itr1_sample_data.json",
                "use_case": "Individual with salary, house property, and other income"
            },
            "ITR-3": {
                "description": "Sample data for ITR-3 (Business Owner)",
                "file": "itr3_sample_data.json",
                "use_case": "Individual with business/profession income"
            },
            "ITR-6": {
                "description": "Sample data for ITR-6 (Company)",
                "file": "itr6_sample_data.json",
                "use_case": "Company tax return with financial statements"
            }
        },
        "notes": [
            "These are simplified templates showing the basic structure",
            "Actual ITR returns require all fields specified in schemas",
            "Date format must be YYYY-MM-DD (ISO 8601)",
            "Numeric values should match the specified data types",
            "Validate against the JSON schemas before submission"
        ]
    }
    
    index_file = samples_dir / 'samples_index.json'
    with open(index_file, 'w') as f:
        json.dump(index, f, indent=2)
    print(f"✓ Created {index_file}")

if __name__ == '__main__':
    generate_sample_itr_files()
    print("\n✓ Sample ITR data files created successfully!")
