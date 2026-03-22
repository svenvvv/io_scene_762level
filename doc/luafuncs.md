# Lua Functions and Variables Reference

## Global Functions

| Name | Description |
|------|-------------|
| GetCurrentMerc | Get the current merc |
| GetMonsterByID | Get monster by ID |
| askch | Ask choice |
| wait | Wait function |
| userch | User choice |
| SetTalkingWithInCode | Set talking with ID in code |
| talk | Talk/print phrase |
| CreateItem | Create an item |
| DropItem | Drop an item |
| DeleteItem | Delete an item |
| GetItem | Get item by name |
| GetWeaponByIndex | Get weapon by index |
| GetClipByIndex | Get clip by index |
| GetShop | Get shop by name |
| OpenShop | Open a shop |
| GetOpenedShop | Get currently opened shop |
| CallShopWithCustomer | Call shop with customer |
| ShowItemInfo | Show item information |
| TextWriter | Create text writer |
| WriteToSave | Write data to save |
| ReadFromSave | Read data from save |
| Log | Log a message |
| dump | Dump function |
| E1PThrow | Throw E1P event |
| AddMeshAction | Add mesh action |
| ClearMeshActions | Clear mesh actions |
| AddEventListener | Add event listener |
| ClearEventListeners | Clear all event listeners |
| RemoveEventListener | Remove event listener |
| HUDState | Get HUD state |
| GetCurrentSectorName | Get current sector name |
| IsRandomSector | Check if sector is random |
| GetSectorPos | Get sector position |
| RegisterShop | Register a shop |
| CreateShop | Create a shop |
| RemoveShop | Remove a shop |
| MoveGroundToShop | Move ground items to shop |
| MessageBox | Show message box |
| GetPlayerSquadMembers | Get player squad members |
| TextParser | Create text parser |
| DropGrenade | Drop a grenade |
| RemoveAllMines | Remove all mines |
| MineExplode | Trigger mine explosion |
| ClearShop | Clear shop contents |
| RecognizeItem | Recognize an item |
| CheckItemUnrecognized | Check if item is unrecognized |
| AddSaveGameHandler | Add save game handler |
| AddNewGameHandler | Add new game handler |
| AddLoadGameHandler | Add load game handler |
| Play3dSound | Play 3D sound |
| IsBattle | Check if in battle |
| HardPause | Hard pause game |
| Config | Create XML config |
| wm | World mesh / GetExtBox |
| AddSmallCover | Add small cover |
| AddSmallCoverFromMerc | Add small cover from merc |
| RemoveSmallCovers | Remove all small covers |
| RemoveSmallCoverByName | Remove small cover by name |
| RemoveSmallCoverByID | Remove small cover by ID |
| RemoveSmallCoverFromLevel | Remove small cover from level |
| GetPlacesByName | Get places by name |
| GetAllPlaces | Get all places |
| sp | Suit packages / TestSuitPackages |
| RND | Random number |
| time | Get game time |
| _print | Print to log |
| console | Console print |
| ClearContextMenuItems | Clear context menu items |
| AddItemContextMenu | Add item to context menu |
| AddContextMenu | Add context menu entry |
| OnItemContextMenu | On item context menu event |
| AddTempItemContextMenu | Add temp item to context menu |
| AddItemCombineHandler | Add item combine handler |
| SetItemWeightCallback | Set item weight callback |
| GetHandsMeta | Get hands metadata |
| TakeInventory | Take inventory |
| ApplyInventory | Apply inventory |
| RequestPlace | Request place creation |
| GetCGL | Get CGL |
| doluawr | Do Lua with result |
| luar | Lua result |
| FilterShop | Filter shop items |
| SkipTime | Skip game time |
| GetTalkerID | Get talker ID |
| CarShop | Open car shop |
| WriteToLog | Write to log file |
| RegisterItemLawStringHandler | Register item law string handler |
| RegisterItemInfoBuildHandler | Register item info build handler |
| RegisterAdditionalMeshActionsHandler | Register additional mesh actions handler |
| SetMeshStage | Set mesh stage |
| _t | Get localized string |
| ParseModCustomConfigs | Parse mod custom configs |
| CreatePlayerPatrol | Create player patrol |
| ForceLoadSector | Force load sector |
| RegisterSector | Register sector |
| CreateGlobalMonster | Create global monster |
| EnumeratePlayerTeamCallback | Enumerate player team callback |
| LoadGlobalMonster | Load global monster |
| ClearLocalAttitudes | Clear local attitudes |
| RebuildSides | Rebuild sides |
| PostData | Post data |
| UserFuncs | (Table containing all user functions) |

## Global Variables (Tables/Constants)

| Name | Type | Description |
|------|------|-------------|
| Vector3 | Table | Vector3 math (Normalize) |
| Matrix4x4 | Table | Matrix math (RotationY) |
| MineStates | Table | Mine state constants (msArmed=3, msHalfMined=1, msMined=2, msNone=0, msUsed=4) |
| HUDType | Table | HUD type constants (hsJournal=4, hsMain=2, hsNewStratMap=3, hsRadioHUD=1, hsShop=0, hsTalkHUD=0) |
| ShopType | Table | Shop type constants (stAutoSafe=2, stContainer=1, stShop=0, stStatic=3) |
| MedikitType | Table | Medikit type constants (medAmpoule=3, medFlask=2, medMedikit=1, medNone=0) |
| OtherItemTypes | Table | Other item type constants (oitBarrel=3, oitCamoKit=7, oitCamouflage=2, oitCleaningKit=6, oitKey=13, oitMedikit=5, oitMineController=1, oitMoney=10, oitNone=0, oitStringTemplate=3, oitTape=8, oitToolkit=4, oitTurtle=9, oitUniform=12) |
| Family | Table | Item family constants (ifWeapon=0, ifBodyArmour=1, ifHeadArmour=2, ifFaceArmour=3, ifSlotArmour=4, ifField=5, ifAmmo=6, ifClip=7, ifAddon=8, ifMine=9, ifOther=10, ifCount=11, ifKey=12) |
| AddonTypes | Table | Addon type constants (adScope=0, adLaser=1, adLight=2, adBipod=3, adSilencer=4, adLauncher=5, adStock=6, adBayonet=7) |
| Skills | Table | Skill constants (skHP=0, skEnergy=1, skEyeSight=2, skHearing=3, skStrength=4, skStamina=5, skDexterity=6, skAgility=7, skReaction=8, skIntellect=9, skExperience=10, skShooting=11, skSniping=12, skGunfighting=13, skHeavyWeapons=14, skThrowing=15, skHandToHand=17, skCamouflage=18, skSapper=19, skMedicine=20, skStealth=21, skCharm=22, skTrade=23, skMechanics=24, skCount=25) |
| PatrolTypes | Table | Patrol type constants (ptRandom=0, ptExitPlace=1, ptDefendPlace=2, ptGuardPlace=3, ptSniperPlace=4, ptCommanderPlace=5, ptMachinegunnerPlace=6, ptKeyPlace=7, ptCarPlace=8, ptSkirmishPlace=9) |

## Engine Table Functions

| Name | Description |
|------|-------------|
| Engine.GetAllItems | Get all items |
| Engine.PlugTypesCount | Get plug types count |
| Engine.DecMoney | Decrease money |
| Engine.IncMoney | Increase money |
| Engine.AddMoney | Add money |
| Engine.GetMoney | Get money |
| Engine.SetMoney | Set money |
| Engine.HideGround | Hide ground |
| Engine.GlobalTime | Get global time |
| Engine.GetDeadList | Get dead list |
| Engine.AddCommand | Add command |
| Engine.GetShopList | Get shop list |
| Engine.GroundHasItems | Check if ground has items |
| Engine.AddGlobalMapIcon | Add global map icon |
| Engine.RemoveGlobalMapIcon | Remove global map icon |
| Engine.UpdateGlobalMapIconTime | Update global map icon time |
| Engine.ClearGlobalMapIcons | Clear global map icons |
| Engine.HideGlobalMapIcon | Hide global map icon |
| Engine.ShowGlobalMapIcon | Show global map icon |
| Engine.GlobalMapIconsSetup | Setup global map icons |

## Util Table Functions

| Name | Description |
|------|-------------|
| Util.SortTableOfStrings | Sort table of strings |

## SQL Table Functions

| Name | Description |
|------|-------------|
| SQL.Query | Execute SQL query |
| SQL.SelectSimple | Simple select query |
| SQL.TableExists | Check if table exists |
| SQL.SelectCell | Select cell |
| SQL.Update | Update query |

## Cast Table Functions

| Name | Description |
|------|-------------|
| _Cast.ItemList | Cast to ItemList |

## ZMonster Metatable Methods

| Name | Description |
|------|-------------|
| ZMonster:GetID | Get monster ID |
| ZMonster:GetName | Get monster name |
| ZMonster:GetINI | Get monster INI name |
| ZMonster:GetItems | Get items |
| ZMonster:GetItemsDeep | Get items deeply |
| ZMonster:GetItemsCountDeep | Get item count deeply |
| ZMonster:DeleteItemsDeep | Delete items deeply |
| ZMonster:DeleteItem | Delete item |
| ZMonster:RemoveItem | Remove item |
| ZMonster:AddItem | Add item |
| ZMonster:AddChangeItemAction | Add change item action |
| ZMonster:Say | Make monster speak |
| ZMonster:HasItem | Check if has item |
| ZMonster:GetHands | Get hands item |
| ZMonster:GetCurrentPose | Get current pose |
| ZMonster:SetAnimationState | Set animation state |
| ZMonster:GetSkill | Get skill level |
| ZMonster:SetSkill | Set skill level |
| ZMonster:UpdateSkill | Update skill |
| ZMonster:GetPos | Get position |
| ZMonster:GetCurrentPlace | Get current place |
| ZMonster:GetDistanceToNearestMine | Get distance to nearest mine |
| ZMonster:SetAdoptation | Set weapon adoptation |
| ZMonster:RiseButt | Rise butt |
| ZMonster:FoldButt | Fold butt |
| ZMonster:IsButtFolded | Check if butt folded |
| ZMonster:DistanceToCar | Get distance to car |
| ZMonster:RemoveItemDeep | Remove item deeply |
| ZMonster:DropStuff | Drop stuff |
| ZMonster:XForm | Transform |
| ZMonster:GetAngles | Get angles |
| ZMonster:SetMinesVision | Set mines vision |
| ZMonster:GetPlaceType | Get place type |

## ItemList Metatable Methods

| Name | Description |
|------|-------------|
| ItemList:GetInfo | Get item info |
| ItemList:GetID | Get item ID |
| ItemList:GetOtherData | Get other data |
| ItemList:IsShopItem | Check if shop item |
| ItemList:GetCondition | Get condition |
| ItemList:GetName | Get name |
| ItemList:GetDescription | Get description |
| ItemList:GetTitle | Get title |
| ItemList:GetRealName | Get real name |
| ItemList:GetNext | Get next item |
| ItemList:SetCondition | Set condition |
| ItemList:SetDirt | Set dirt |
| ItemList:GetDirt | Get dirt |
| ItemList:ChangeItemType | Change item type |
| ItemList:GetAddons | Get addons |
| ItemList:RemoveAddon | Remove addon |
| ItemList:AttachAddon | Attach addon |
| ItemList:GetStdPlugs | Get standard plugs |
| ItemList:GetClip | Get clip |
| ItemList:GetBullet | Get bullet |
| ItemList:SetBullet | Set bullet |
| ItemList:Next | Get next (iterator) |
| ItemList:RemoveClip | Remove clip |
| ItemList:GetMeta | Get metadata |
| ItemList:GetAddonType | Get addon type |
| ItemList:GetFamily | Get family |
| ItemList:GetLevel | Get level |
| ItemList:GetINIPrice | Get INI price |
| ItemList:DecSubCount | Decrease subcount |
| ItemList:GetWeight | Get weight |
| ItemList:GetBulletCount | Get bullet count |
| ItemList:SetBulletCount | Set bullet count |
| ItemList:IsBuiltIn | Check if built-in |
| ItemList:GetContainer | Get container |
| ItemList:Copy | Copy item |
| ItemList:Delete | Delete item |
| ItemList:GetMineData | Get mine data |
| ItemList:GetHeat | Get heat |
| ItemList:SetHeat | Set heat |
| ItemList:AddUpgrade | Add upgrade |
| ItemList:RemoveUpgrade | Remove upgrade |
| ItemList:GetUpgrades | Get upgrades |
| ItemList:CreateTradeInfo | Create trade info |
| ItemList:SetHint | Set hint |
| ItemList:SetNext | Set next |
| ItemList:SetMoney | Set money |
| ItemList:GetMoney | Get money |
| ItemList:AddMoney | Add money |
| ItemList:DecMoney | Decrease money |
| ItemList:IsPrivate | Check if private |

## Item Metatable Methods

| Name | Description |
|------|-------------|
| Item:GetID | Get item ID |
| Item:GetOtherInfo | Get other info |
| Item:GetAddonInfo | Get addon info |
| Item:GetName | Get name |
| Item:GetDescription | Get description |
| Item:GetRealName | Get real name |
| Item:GetFamily | Get family |
| Item:GetMisfireProb | Get misfire probability |
| Item:GetAddonType | Get addon type |
| Item:GetWeight | Get weight |
| Item:GetCaliber | Get caliber |
| Item:GetBurstFireTime | Get burst fire time |
| Item:GetHeatCapacity | Get heat capacity |
| Item:GetBurstHitStart | Get burst hit start |
| Item:GetSpecificInfo | Get specific info |
| Item:IsGrenade | Check if grenade |
| Item:GetPlugType | Get plug type |
| Item:CanPlugAddon | Check if can plug addon |
| Item:CanPlugClip | Check if can plug clip |
| Item:GetSilencingValue | Get silencing value |

## OtherData Metatable Methods

| Name | Description |
|------|-------------|
| OtherData:GetCanContainItem | Check if can contain item |
| OtherData:SubContent | Get sub-content |
| OtherData:GetMaxItems | Get max items |
| OtherData:GetSubType | Get sub type |
| OtherData:GetOtherType | Get other type |
| OtherData:GetMedikitType | Get medikit type |

## ContainerData Metatable Methods

| Name | Description |
|------|-------------|
| ContainerData:GetItems | Get items |
| ContainerData:RemoveItem | Remove item |
| ContainerData:AddItem | Add item |

## GroundObject Metatable Methods

| Name | Description |
|------|-------------|
| GroundObject:GetItem | Get item |

## MineSpecificData Metatable Methods

| Name | Description |
|------|-------------|
| MineSpecificData:GetState | Get mine state |
| MineSpecificData:SetState | Set mine state |

## AddonInfo Metatable Methods

| Name | Description |
|------|-------------|
| AddonInfo:GetID | Get addon ID |
| AddonInfo:GetType | Get addon type |

## OtherSpecificData Metatable Methods

| Name | Description |
|------|-------------|
| OtherSpecificData:SetItemsCount | Set items count |
| OtherSpecificData:GetItemsCount | Get items count |
| OtherSpecificData:GetUsages | Get usages |
| OtherSpecificData:SetUsages | Set usages |
| OtherSpecificData:IncUsages | Increment usages |
| OtherSpecificData:GetStackSize | Get stack size |

## StaticWorldMeshData Metatable Methods

| Name | Description |
|------|-------------|
| StaticWorldMeshData:GetName | Get name |
| StaticWorldMeshData:GetAction | Get action |
| StaticWorldMeshData:GetDestructibleIndex | Get destructible index |
| StaticWorldMeshData:GetThrowEvent | Get throw event |
| StaticWorldMeshData:GetLevelBoxName | Get level box name |
| StaticWorldMeshData:GetLevelBoxID | Get level box ID |

## Shop Metatable Methods

| Name | Description |
|------|-------------|
| Shop:AddItem | Add item to shop |
| Shop:RemoveItem | Remove item from shop |
| Shop:GetContent | Get shop content |
| Shop:SendItemsToServer | Send items to server |
| Shop:GetItemsFromServer | Get items from server |
| Shop:GetName | Get shop name |
| Shop:GetType | Get shop type |
| Shop:GetUpPrice | Get upgrade price |

## XMLConfig Metatable Methods

| Name | Description |
|------|-------------|
| Config:close | Close config |
| Config:root | Get root node |
| Config:XPath | XPath query |

## XMLNode Metatable Methods

| Name | Description |
|------|-------------|
| XMLNode:AttrInt | Get attribute as int |
| XMLNode:AttrFloat | Get attribute as float |
| XMLNode:AttrStr | Get attribute as string |
| XMLNode:XPath | XPath query |
| XMLNode:Attributes | Get attributes |

## TiXmlAttribute Metatable Methods

| Name | Description |
|------|-------------|
| TiXmlAttribute:Name | Get attribute name |
| TiXmlAttribute:Value | Get attribute value |

## TextParser Metatable Methods

| Name | Description |
|------|-------------|
| TextParser:close | Close parser |
| TextParser:TestEOF | Test end of file |
| TextParser:TestIdent | Test identifier |
| TextParser:ReadString | Read string |
| TextParser:SkipIdent | Skip identifier |
| TextParser:ReadFloat | Read float |
| TextParser:SkipAnyIdent | Skip any identifier |
| TextParser:ReadInt | Read integer |
| TextParser:IntToken | Get int token |
| TextParser:ReadIdent | Read identifier |

## TextWriter Metatable Methods

| Name | Description |
|------|-------------|
| TextWriter:close | Close writer |
| TextWriter:WriteInt | Write integer |
| TextWriter:WriteFloat | Write float |
| TextWriter:WriteString | Write string |
| TextWriter:WriteIdent | Write identifier |

## SmallCoverData Metatable Methods

| Name | Description |
|------|-------------|
| SmallCoverData:GetID | Get ID |
| SmallCoverData:GetHealth | Get health |
| SmallCoverData:SetHealth | Set health |
| SmallCoverData:GetSaveInSector | Get save in sector flag |
| SmallCoverData:SetSaveInSector | Set save in sector flag |
| SmallCoverData:PlaceInSector | Place in sector |
| SmallCoverData:GetObjFileName | Get object file name |
| SmallCoverData:GetCurrentActorFileName | Get current actor file name |
| SmallCoverData:SetCar | Set car |
| SmallCoverData:SetActionName | Set action name |

## MetaStruct Metatable Methods

| Name | Description |
|------|-------------|
| MetaStruct:Get | Get value |
| MetaStruct:Set | Set value |
| MetaStruct:Remove | Remove value |
| MetaStruct:CreateMeta | Create metatable |

## SectorPlace Metatable Methods

| Name | Description |
|------|-------------|
| SectorPlace:Pos | Get position |
| SectorPlace:GetName | Get name |
| SectorPlace:GetType | Get type |

## Raw Metatable Methods

| Name | Description |
|------|-------------|
| Raw:ToRaw | Convert to raw value |
| Raw:ToInt | Convert to integer |
| Raw:ToFloat | Convert to float |
| Raw:ToBool | Convert to boolean |
| Raw:ToString | Convert to string |
| Raw:ToStr | Convert to string (alias) |

## UserFuncs Table Functions

| Name | Description |
|------|-------------|
| UserFuncs.StartParsing | Start parsing |
| UserFuncs.StopParsing | Stop parsing |
| UserFuncs.TestIdent | Test identifier |
| UserFuncs.SkipIdentsUntil | Skip identifiers until |
| UserFuncs.SkipAnyIdent | Skip any identifier |
| UserFuncs.ReadString | Read string |
| UserFuncs.TestEOF | Test end of file |
| UserFuncs.GetPlayerMoney | Get player money |
| UserFuncs.SetPlayerMoney | Set player money |
| UserFuncs.GetNameByININame | Get name by INI name |
| UserFuncs.LoadGlobalMonster | Load global monster |
| UserFuncs.StartQuestTalk | Start quest talk |
| UserFuncs.FinishQuestTalk | Finish quest talk |
| UserFuncs.DisplaySystemMessage | Display system message |
| UserFuncs.LoadLocalMonster | Load local monster |
| UserFuncs.SetLocalRelations | Set local relations |
| UserFuncs.ClearLocalAttitudes | Clear local attitudes |
| UserFuncs.RebuildSides | Rebuild sides |
| UserFuncs.PrintUF_ | Print UF (debug) |
| UserFuncs.DumpUF | Dump UF |
| UserFuncs.PrintToJournalExact | Print to journal exact |
| UserFuncs.RegisterSector | Register sector |
| UserFuncs.UnregisterSector | Unregister sector |
| UserFuncs.SetSectorOwnerInCode | Set sector owner in code |
| UserFuncs.DoLoadSectorFromCode | Load sector from code |
| UserFuncs.QuietLoadingProgress | Quiet loading progress |
| UserFuncs.StopTheGame | Stop the game |
| UserFuncs.ExitFromSector | Exit from sector |
| UserFuncs.GoToPlace | Go to place |
| UserFuncs.SetToPlace | Set to place |
| UserFuncs.AddItemInCode | Add item in code |
| UserFuncs.DelItemInCode | Delete item in code |
| UserFuncs.HasItemInCode | Check if has item in code |
| UserFuncs.GetCurrentPlace | Get current place |
| UserFuncs.PlayerInSector | Check if player in sector |
| UserFuncs.GetCurrentSectorName | Get current sector name |
| UserFuncs.DestinationPlace | Get destination place |
| UserFuncs.HasActiveActions | Check if has active actions |
| UserFuncs.CreateGlobalMonster | Create global monster |
| UserFuncs.CreateNewPatrol | Create new patrol |
| UserFuncs.AddGotoOrder | Add goto order |
| UserFuncs.AttackPatrol | Attack patrol |
| UserFuncs.CancelAttackOrder | Cancel attack order |
| UserFuncs.FollowPatrol | Follow patrol |
| UserFuncs.UpdatePatrolVisibility | Update patrol visibility |
| UserFuncs.CreatePlayerPatrol | Create player patrol |
| UserFuncs.DeletePatrol | Delete patrol |
| UserFuncs.RND | Random number |
| UserFuncs.PrintAssert | Print assertion |
| UserFuncs.EnumeratePlayerTeamCallback | Enumerate player team callback |
| UserFuncs.SkipTime | Skip time |
| UserFuncs.GetMinutesTo | Get minutes to |
| UserFuncs.SetMayExitFromSector | Set may exit from sector |
| UserFuncs.DoUnloadCurrentSector | Unload current sector |
| UserFuncs.SetDisplayImage | Set display image |
| UserFuncs.ClearDisplayImage | Clear display image |
| UserFuncs.GetTravelTime | Get travel time |
| UserFuncs.GetTravelTimeTo | Get travel time to |
| UserFuncs.DisplayPhrase | Display phrase |
| UserFuncs.HardPauseGame | Hard pause game |
| UserFuncs.AddSectorItem | Add sector item |
| UserFuncs.DoUnloadSectorFromCode | Unload sector from code |
| UserFuncs.ThrowFireMessages | Throw fire messages |
| UserFuncs.ForceKill | Force kill |
| UserFuncs.CanSee | Check if can see |
| UserFuncs.ShowNPC | Show NPC |
| UserFuncs.SetTimer | Set timer |
| UserFuncs.ShowBattle | Show battle |
| UserFuncs.HideBattle | Hide battle |
| UserFuncs.EnumerateNearbyPatrols | Enumerate nearby patrols |
| UserFuncs.GetDistanceFromItem | Get distance from item |
| UserFuncs.CanHear | Check if can hear |
| UserFuncs.GetDistanceFromMonster | Get distance from monster |
| UserFuncs.UnloadGlobalMonster | Unload global monster |
| UserFuncs.ForceKillByID | Force kill by ID |
| UserFuncs.ShowSector | Show sector |
| UserFuncs.ShowPlaceInSector | Show place in sector |
| UserFuncs.SetLockInSector | Set lock in sector |
| UserFuncs.SetMine | Set mine |
| UserFuncs.EndGame | End game |
| UserFuncs.SetTalkingWithInCode | Set talking with in code |
| UserFuncs.ShowMovie | Show movie |
| UserFuncs.ShowSex | Show sex scene |
| UserFuncs.ShowEnd | Show ending |
| UserFuncs.ChangeModel | Change model |
| UserFuncs.ChangeCombatant | Change combatant |
| UserFuncs.ChangeArmy | Change army |
| UserFuncs.ChangeRank | Change rank |
| UserFuncs.AddNonDeletableAction | Add non-deletable action |
| UserFuncs.RegisterShop | Register shop |
| UserFuncs.CallShop | Call shop |
| UserFuncs.AddItemToSafe | Add item to safe |
| UserFuncs.RemoveItemFromSafe | Remove item from safe |
| UserFuncs.SetDiscount | Set discount |
| UserFuncs.GetSexByID | Get sex by ID |
| UserFuncs.GetTalkerID | Get talker ID |
| UserFuncs.ShowMechanicDialog | Show mechanic dialog |
| UserFuncs.IsSectorNearby | Check if sector nearby |
| UserFuncs.DumpQuestState | Dump quest state |
| UserFuncs.SetCurrentGameLevel | Set current game level |
| UserFuncs.PlayerKnowsSector | Check if player knows sector |
| UserFuncs.DeleteFromSectorByININame | Delete from sector by INI name |
| UserFuncs.GetNationality | Get nationality |
| UserFuncs.GetHealth | Get health |
| UserFuncs.SetHealth | Set health |
| UserFuncs.GetAttribute | Get attribute |
| UserFuncs.SetAttribute | Set attribute |
| UserFuncs.AddUseAction | Add use action |
| UserFuncs.SQRT | Square root |
| UserFuncs.SetNumberOfItemInShop | Set number of item in shop |
| UserFuncs.GetTotalNumberOfItemsInShop | Get total number of items in shop |
| UserFuncs.GetShopItem | Get shop item |
| UserFuncs.GetItemLevel | Get item level |
| UserFuncs.GetItemFamily | Get item family |
| UserFuncs.GetItemPrice | Get item price |
| UserFuncs.HasLocalEnemy | Check if has local enemy |
| UserFuncs.AddCar | Add car |
| UserFuncs.HasCar | Check if has car |
| UserFuncs.MakeExplosion | Make explosion |
| UserFuncs.LeaveCar | Leave car |
| UserFuncs.SetReputationInSector | Set reputation in sector |
| UserFuncs.SetProfessionalship | Set professionalship |
| UserFuncs.SetReputation | Set reputation |
| UserFuncs.ClearWounds | Clear wounds |
| UserFuncs.AddWaitAction | Add wait action |
| UserFuncs.AddTurnToAction | Add turn to action |
| UserFuncs.ClearActions | Clear actions |
| UserFuncs.GetPlayerTalkerID | Get player talker ID |
| UserFuncs.GetCarItemsTotalPrice | Get car items total price |
| UserFuncs.SellCarItems | Sell car items |
| UserFuncs.HighlightPatrol | Highlight patrol |
| UserFuncs.DeHighlightPatrol | De-highlight patrol |
| UserFuncs.GetNumberOfItemInShop | Get number of item in shop |
| UserFuncs.GetItemInHands | Get item in hands |
| UserFuncs.GetDisplayItemName | Get display item name |
| UserFuncs.TryEnterSector | Try to enter sector |
| UserFuncs.GoToMonster | Go to monster |
| UserFuncs.GetConditionOfItemInHands | Get condition of item in hands |
| UserFuncs.GetResourceConditionOfItemInHands | Get resource condition of item in hands |
| UserFuncs.SetConditionOfItemInHands | Set condition of item in hands |
| UserFuncs.GetNumberOfAttachments | Get number of attachments |
| UserFuncs.GetAttachmentName | Get attachment name |
| UserFuncs.GetAttachmentCondition | Get attachment condition |
| UserFuncs.SetAttachmentCondition | Set attachment condition |
| UserFuncs.StartBriefing | Start briefing |
| UserFuncs.SetAvailableMerc | Set available merc |
| UserFuncs.ResetStats | Reset stats |
| UserFuncs.ShowStatsScreen | Show stats screen |
| UserFuncs.Briefing_AllowHire | Briefing: allow hire |
| UserFuncs.Briefing_AllowInventory | Briefing: allow inventory |
| UserFuncs.Briefing_AllowCar | Briefing: allow car |
| UserFuncs.Briefing_AllowInfo | Briefing: allow info |
| UserFuncs.Briefing_SetMissionDescription | Briefing: set mission description |
| UserFuncs.Briefing_SetMissionPrimaryGoal | Briefing: set primary goal |
| UserFuncs.Briefing_SetMissionSecondaryGoal | Briefing: set secondary goal |
| UserFuncs.Briefing_SetMissionOwnerName | Briefing: set owner name |
| UserFuncs.Briefing_SetMissionOwnerFace | Briefing: set owner face |
| UserFuncs.Briefing_SetSector | Briefing: set sector |
| UserFuncs.SetMayOpenGlobalMap | Set may open global map |
| UserFuncs.SetQuestObjCursorHint | Set quest objective cursor hint |
| UserFuncs.SetMayUseQuestObj | Set may use quest object |
| UserFuncs.CallShopAndStore | Call shop and store |
| UserFuncs.MoveInventoryToStore | Move inventory to store |
| UserFuncs.SetAvailableCar | Set available car |
| UserFuncs.DestructObject | Destruct object |
| UserFuncs.Briefing_SetMissionInfo | Briefing: set mission info |
| UserFuncs.ListenForMonsterEvents | Listen for monster events |
| UserFuncs.NotListenForMonsterEvents | Stop listening for monster events |
| UserFuncs.CreateNewPatrolOnPoint | Create new patrol on point |
| UserFuncs.AddGotoPointOrder | Add goto point order |
| UserFuncs.SetSquadVisRange | Set squad visibility range |
| UserFuncs.Briefing_SetMissionInfoName | Briefing: set mission info name |
| UserFuncs.Briefing_SetMissionInfoFace | Briefing: set mission info face |
| UserFuncs.MoveGroundToStore | Move ground to store |
| UserFuncs.IsMonsterInPlace | Check if monster in place |
| UserFuncs.Briefing_SetMaxTeamSize | Briefing: set max team size |
| UserFuncs.SetStatsStatus | Set stats status |
| UserFuncs.SetEnergy | Set energy |
| UserFuncs.GetMonsterWearName | Get monster wear name |
| UserFuncs.MoveCarInventoryToStore | Move car inventory to store |
| UserFuncs.TempFunc181 | (Temporary function 181) |
| UserFuncs.TempFunc182 | (Temporary function 182) |
| UserFuncs.SetItemUseString | Set item use string |
| UserFuncs.GetCurrentMerc | Get current merc |
| UserFuncs.ChangeItemOwner | Change item owner |
| UserFuncs.ShowMap | Show map |
| UserFuncs.EnableSaveOnBattle | Enable save on battle |
| UserFuncs.ShowDialog | Show dialog |
| UserFuncs.SetItemCondition | Set item condition |
| UserFuncs.GetConfig | Get config |
| UserFuncs.GetConfigNodeSet | Get config node set |
| UserFuncs.GetNodeSetSize | Get node set size |
| UserFuncs.GetNodeSetItem | Get node set item |
| UserFuncs.GetNodeValueInt | Get node value as int |
| UserFuncs.GetNodeValueString | Get node value as string |
| UserFuncs.GetNodeAttributeInt | Get node attribute as int |
| UserFuncs.GetNodeAttributeString | Get node attribute as string |
| UserFuncs.GetConfigInt | Get config int |
| UserFuncs.GetConfigString | Get config string |
| UserFuncs.GetNodeInt | Get node int |
| UserFuncs.GetNodeString | Get node string |
| UserFuncs.CloseConfig | Close config |
| UserFuncs.CloseNode | Close node |
| UserFuncs.CloseNodeSet | Close node set |
| UserFuncs.SaveConfig | Save config |
| UserFuncs.GetNodeSetValueInt | Get node set value as int |
| UserFuncs.GetNodeSetValueString | Get node set value as string |
| UserFuncs.GetNodeSetAttributeInt | Get node set attribute as int |
| UserFuncs.GetNodeSetAttributeString | Get node set attribute as string |
| UserFuncs.CreateNode | Create node |
| UserFuncs.SetNodeValue | Set node value |
| UserFuncs.SetNodeAttribute | Set node attribute |
| UserFuncs.AppendNodeToConfig | Append node to config |
| UserFuncs.AppendNode | Append node |
| UserFuncs.GetPlayerInventory | Get player inventory |
| UserFuncs.GetCarItemCount | Get car item count |
| UserFuncs.AddCarItem | Add car item |
| UserFuncs.AddCarItemById | Add car item by ID |
| UserFuncs.RemoveCarItem | Remove car item |
| UserFuncs.RemoveCarItemById | Remove car item by ID |
| UserFuncs.DeleteCarItem | Delete car item |
| UserFuncs.DeleteCarItemById | Delete car item by ID |
| UserFuncs.GetInventoryItemCount | Get inventory item count |
| UserFuncs.DeleteInventoryItem | Delete inventory item |
| UserFuncs.DeleteInventoryItemById | Delete inventory item by ID |
| UserFuncs.RemoveInventoryItem | Remove inventory item |
| UserFuncs.RemoveInventoryItemById | Remove inventory item by ID |
| UserFuncs.AddInventoryItem | Add inventory item |
| UserFuncs.AddInventoryItemById | Add inventory item by ID |
| UserFuncs.GetPlayerInventoryByINI | Get player inventory by INI |
| UserFuncs.IsFileExists | Check if file exists |
| UserFuncs.GetAttributePerm | Get attribute perm |
| UserFuncs.SetAttributePerm | Set attribute perm |
| UserFuncs.SetDiscountEx | Set discount extended |
| UserFuncs.GetDiscount | Get discount |
| UserFuncs.GetHandsItemResource | Get hands item resource |
| UserFuncs.GetItemResourceById | Get item resource by ID |
| UserFuncs.MoveItemToShop | Move item to shop |
| UserFuncs.MoveCarItemsToShop | Move car items to shop |
| UserFuncs.CallSpecShop | Call special shop |
| UserFuncs.GetHandsItemId | Get hands item ID |
| UserFuncs.GetStackSize | Get stack size |
| UserFuncs.GetBoxAmmoCount | Get box ammo count |
| UserFuncs.FindInventoryItem | Find inventory item |
| UserFuncs.SetPatrolSpeed | Set patrol speed |
| UserFuncs.GetClipPlugType | Get clip plug type |
| UserFuncs.PrintToLog | Print to log |
| UserFuncs.GetItemINIPrice | Get item INI price |
| UserFuncs.RailRoadAutoSave | RailRoad auto save |
| UserFuncs.GetItemWeight | Get item weight |
| UserFuncs.GetItemLevelEx | Get item level extended |
| UserFuncs.ReadInt | Read integer |
| UserFuncs.ReadFloat | Read float |
| UserFuncs.GetHLASkill | Get HLA skill |
| UserFuncs.SetHLASkill | Set HLA skill |
| UserFuncs.MoveInventoryToShop | Move inventory to shop |
| UserFuncs.RestoreMaxStamina | Restore max stamina |
| UserFuncs.MonsterSetPose | Monster set pose |
| UserFuncs.MonsterGetPose | Monster get pose |
| UserFuncs.MonsterGetWalkType | Monster get walk type |
| UserFuncs.MonsterSetPoseImmediate | Monster set pose immediate |
| UserFuncs.MonsterClearActions | Monster clear actions |
| UserFuncs.MonsterSetLightState | Monster set light state |
| UserFuncs.GetItemSubcount | Get item subcount |
| UserFuncs.MonsterDropItem | Monster drop item |
| UserFuncs.MonsterRemoveItem | Monster remove item |
| UserFuncs.SetItemSubcount | Set item subcount |
| UserFuncs.StackableItemsEnabled | Check if stackable items enabled |
| UserFuncs.GetWoundsBitmask | Get wounds bitmask |
| UserFuncs.GetBit | Get bit |
| UserFuncs.GetWoundsCount | Get wounds count |
| UserFuncs.WriteToLog | Write to log |
| UserFuncs.MoveShopContent | Move shop content |
| UserFuncs.PrintToConsole | Print to console |
| UserFuncs.SetShopMoney | Set shop money |
| UserFuncs.GetShopMoney | Get shop money |
| UserFuncs.MoveGroundItemsToShop | Move ground items to shop |
| UserFuncs.GetGroundItemsPrice | Get ground items price |
| UserFuncs.DeleteGroundItems | Delete ground items |
| UserFuncs.GetCurrentShopName | Get current shop name |
| UserFuncs.GetShopDisplayName | Get shop display name |
| UserFuncs.DoLua | Execute Lua code |
| UserFuncs.MoveShopToCar | Move shop to car |
| UserFuncs.ItemGetAddon | Item get addon |
| UserFuncs.MonsterGetShocked | Monster get shocked |
| UserFuncs.SetItemMoneyCount | Set item money count |
| UserFuncs.CheckBayonet | Check bayonet |
| UserFuncs.FindNextWeaponItem | Find next weapon item |
| UserFuncs.GetWeaponCount | Get weapon count |
| UserFuncs.GetItemININameByIndex | Get item INI name by index |
| UserFuncs.GetDisplayItemNameByIndex | Get display item name by index |
| UserFuncs.GetWeaponClass | Get weapon class |
| UserFuncs.GetWeaponByWeaponIndex | Get weapon by index |
| UserFuncs.CreateShopItemsAndMove | Create shop items and move |
| UserFuncs.GetGameTime | Get game time |
| UserFuncs.ClearMercsContractTimeout | Clear mercs contract timeout |
| UserFuncs.SetMercContractTimeout | Set merc contract timeout |
| UserFuncs.SetMercWeaponAdoptation | Set merc weapon adoptation |
| UserFuncs.RecognizeItem | Recognize item |
| UserFuncs.CheckItemUnrecognized | Check item unrecognized |
| UserFuncs.ClearShop | Clear shop |
| UserFuncs.GetItemFromSafe | Get item from safe |
| UserFuncs.RemoveItemFromSafeByID | Remove item from safe by ID |
| UserFuncs.RemoveItemFromShop | Remove item from shop |
| UserFuncs.DeleteItemByID | Delete item by ID |
| UserFuncs.DropArmedGrenade | Drop armed grenade |
| UserFuncs.RemoveAllMines | Remove all mines |
| UserFuncs.DecreaseItemCount | Decrease item count |
| UserFuncs.SaveLocalMonsterInventory | Save local monster inventory |
| UserFuncs.LoadLocalMonsterInventory | Load local monster inventory |
| UserFuncs.ClearGroupInventory | Clear group inventory |
| UserFuncs.RequestPlaceCreation | Request place creation |
| UserFuncs.GetItemOtherType | Get item other type |
| UserFuncs.DoLuaWithResult | Do Lua with result |
| UserFuncs.LuaResultInt | Lua result int |
| UserFuncs.LuaResultString | Lua result string |
| UserFuncs.AddSlashes | Add slashes |
