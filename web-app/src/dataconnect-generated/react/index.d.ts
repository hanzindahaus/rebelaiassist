import { CreateMovieListData, GetPublicMovieListsData, GetMyMovieListsData, AddMovieToListData, AddMovieToListVariables } from '../';
import { UseDataConnectQueryResult, useDataConnectQueryOptions, UseDataConnectMutationResult, useDataConnectMutationOptions} from '@tanstack-query-firebase/react/data-connect';
import { UseQueryResult, UseMutationResult} from '@tanstack/react-query';
import { DataConnect } from 'firebase/data-connect';
import { FirebaseError } from 'firebase/app';


export function useCreateMovieList(options?: useDataConnectMutationOptions<CreateMovieListData, FirebaseError, void>): UseDataConnectMutationResult<CreateMovieListData, undefined>;
export function useCreateMovieList(dc: DataConnect, options?: useDataConnectMutationOptions<CreateMovieListData, FirebaseError, void>): UseDataConnectMutationResult<CreateMovieListData, undefined>;

export function useGetPublicMovieLists(options?: useDataConnectQueryOptions<GetPublicMovieListsData>): UseDataConnectQueryResult<GetPublicMovieListsData, undefined>;
export function useGetPublicMovieLists(dc: DataConnect, options?: useDataConnectQueryOptions<GetPublicMovieListsData>): UseDataConnectQueryResult<GetPublicMovieListsData, undefined>;

export function useGetMyMovieLists(options?: useDataConnectQueryOptions<GetMyMovieListsData>): UseDataConnectQueryResult<GetMyMovieListsData, undefined>;
export function useGetMyMovieLists(dc: DataConnect, options?: useDataConnectQueryOptions<GetMyMovieListsData>): UseDataConnectQueryResult<GetMyMovieListsData, undefined>;

export function useAddMovieToList(options?: useDataConnectMutationOptions<AddMovieToListData, FirebaseError, AddMovieToListVariables>): UseDataConnectMutationResult<AddMovieToListData, AddMovieToListVariables>;
export function useAddMovieToList(dc: DataConnect, options?: useDataConnectMutationOptions<AddMovieToListData, FirebaseError, AddMovieToListVariables>): UseDataConnectMutationResult<AddMovieToListData, AddMovieToListVariables>;
